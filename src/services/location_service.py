import duckdb
import pandas as pd
import osmnx as ox
import unicodedata as ucd

from pathlib import Path
from rapidfuzz import process
from rapidfuzz.distance.Levenshtein import normalized_distance, distance


class LocationService:
    
    @staticmethod
    def clean_accents(text):
        
        if not text: return False 
        
        normalized = ucd.normalize('NFKD', text)
        
        final = ''.join([ c for c in normalized if ucd.combining(c) == 0])
        
        return final.strip().lower()

    @staticmethod
    def clean_location(location):

        if not location:
            return False
        
        local = LocationService.clean_accents(location)

        archive_path = Path(__file__).parent.parent.parent / 'world_names_pt.csv'

        reference = pd.read_csv(archive_path)['name'].to_list()

        result = process.extract(local, reference, scorer=normalized_distance, limit=20)
        
        if not result and not isinstance(result, list):
            return False 
        
        result = [ LocationService.clean_accents(item[0]) for item in result] 
        
        result = [ (item, distance(local, item )) for item in result]
        
        min_diff = min([ item[1] for item in result])
        
        result = [ item[0] for item in result if item[1] == min_diff]
        
        if len(result) == 1:
            return result[0]
        
        for item in result:
            
            if item == local:
                return item 
            
        return result[0]    

    @staticmethod
    def __get_coordanates(location):

        location_cleaned = LocationService.clean_location(location)

        if not location_cleaned:
            return

        gdf = ox.geocode_to_gdf(location_cleaned)

        lon_min, lat_min, lon_max, lat_max = gdf.total_bounds

        result = {
            "min_lat": float(lat_min),
            "max_lat": float(lat_max),
            "min_lon": float(lon_min),
            "max_lon": float(lon_max)
        }

        return result

    @staticmethod
    def spots_radar(location):

        local = LocationService.__get_coordanates(location)

        if not local:
            return False

        with duckdb.connect() as con:

            con.execute("INSTALL spatial; LOAD spatial;")
            con.execute("INSTALL httpfs;  LOAD httpfs;")

            con.execute("SET s3_region='us-west-2';")
            con.execute("SET threads=8;")
            con.execute("SET memory_limit='2GB';")

            min_lon = local['min_lon']
            max_lon = local['max_lon']
            min_lat = local['min_lat']
            max_lat = local['max_lat']

            query = f"""
            SELECT
                names.primary   AS nome,
                basic_category  AS categoria,
                ST_Y(geometry)  AS latitude,
                ST_X(geometry)  AS longitude,
                confidence      AS confianca
            FROM read_parquet(
                's3://overturemaps-us-west-2/release/2026-05-20.0/theme=places/type=place/*',
                hive_partitioning = 1
            )
            WHERE
                bbox.xmin >= {min_lon} AND bbox.xmax <= {max_lon}
                AND bbox.ymin >= {min_lat} AND bbox.ymax <= {max_lat}

                AND (
                    basic_category LIKE '%tourism%'
                    OR basic_category LIKE '%museum%'
                    OR basic_category LIKE '%landmark%'
                    OR basic_category LIKE '%historic%'
                    OR basic_category LIKE 'park'
                    OR basic_category LIKE '%attraction%'
                    OR basic_category LIKE '%zoo%'
                    OR basic_category LIKE '%beach%'
                    OR basic_category LIKE '%lake%'
                    OR basic_category LIKE '%nature_reserve%'
                )

                AND basic_category NOT LIKE '%site%'
                AND basic_category NOT LIKE '%parking%'

                AND confidence >= 0.8

            ORDER BY confidence DESC
            LIMIT 10;
            """

            try:
                df = con.execute(query).df()

                df = df[~df['categoria'].isin(['historic_site', 'parking'])]

                if not df.empty:
                    return df['nome'].to_list()
                else:
                    print("Nenhum ponto de interesse turístico mapeado nesta região.")

            except Exception as e:
                print(f"❌ Erro na consulta em nuvem: {e}")