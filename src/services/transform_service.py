import json

class TransformService:
    
    @staticmethod
    def parse_image_search(images_search: list):
        
        result = []
        
        for spot, img in images_search:
            
            temp = {
                'title': spot,
                'image': img.get('image'),
                'url': img.get('url')
            }
            
            temp['string_format'] = json.dumps(temp)
            
            result.append(temp)
            
        return result      
                
                