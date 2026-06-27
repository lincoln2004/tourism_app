from ddgs import DDGS 

class SearchService: 
    
    @staticmethod
    def search(search: str, max: int):
        
        engine = DDGS()
        
        try: 
            return engine.text(f'pontos turísticos {search}', max_results=max, safesearch="on")
        except:
            return [] 
       
    @staticmethod    
    def image(search: str, max: int = 1):
        engine = DDGS()
        
        try: 
            return engine.images(f'imagem iconica de {search}', max_results=max, safesearch="on")
        except:
            return [] 
    
    @staticmethod    
    def image_bulk(search: list):
        engine = DDGS()
        
        try: 
            result = []
            
            for item in search:
                
                img = engine.images(f'imagem iconica de {item}', max_results=1, safesearch="on")[0]
                result.append(img)
                
            return result    
        except:
            return []     