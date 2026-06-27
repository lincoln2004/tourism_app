import json, requests, os

from markdown import markdown
from bs4 import BeautifulSoup


class AIService:
    
    @staticmethod
    def describe(local):
        
        try: 
            response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv('OPEN-ROUTER')}",
                "Content-Type": "application/json",
            },
            data=json.dumps({
                "model": "openrouter/free",
                "messages": [
                    {
                        "role": "system", "content": "você agora é um guia turístico, e vai descrever apenas o que for pedido, sem introdução, mensagens, e sinais. Apenas o que for pedido para ser descrito, e seja um lugar geográfico, cidade, país ou ponto turístico. Se não for responda 'False'. para resposta final retorne um object com: descricao e nome (nome entendido)"
                    },
                    {
                        "role": "user", "content": f"descreva {local}"
                    }
                ]
            })
            )
            
            temp = response.json().get('choices')[0].get('message').get('content')
            
            if 'False' not in temp:
                temp = json.loads(temp)
                temp['descricao'] = BeautifulSoup(  markdown(temp.get('descricao')), 'html.parser'  ).get_text()
                return temp
            
            raise Exception('its not a region') 
        except Exception as e:
            print(f'\n\n{e}')
            return         
    
    @staticmethod
    def clean_location_name(location):
        
        try: 
            response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv('OPEN-ROUTER')}",
                "Content-Type": "application/json",
            },
            data=json.dumps({
                "model": "openrouter/free",
                "messages": [
                    {
                        "role": "system", "content": "você agora é um guia turístico, e vai descrever apenas o que for pedido, sem introdução, mensagens, e sinais. Apenas o que for pedido para ser descrito, e seja um lugar geográfico, cidade, país ou ponto turístico. Se não for responda 'False'. para resposta final apenas retorne o nome entendido"
                    },
                    {
                        "role": "user", "content": f"{location}"
                    }
                ]
            })
            )
            
            temp = response.json().get('choices')[0].get('message').get('content')
            
            if 'False' not in temp:
                return temp
            
            raise Exception('its not a region') 
        except Exception as e:
            print(f'\n\n{e}')
            return         
    
    @staticmethod
    def find_spots(content):
        
        try: 

            response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv('OPEN-ROUTER')}",
                "Content-Type": "application/json",
            },
            data=json.dumps({
                "model": "openrouter/free",
                "messages": [
                    {
                        "role": "system", "content": "você agora é um guia turístico, e vai descrever apenas o que for pedido, sem introdução, mensagens, e sinais. Apenas o que for pedido para ser descrito, e seja ponto geográfico, com pontos turísticos. Se não for responda 'False'. para resposta final retorne um array dos pontos turísticos icônicos"
                    },
                    {
                        "role": "user",
                        "content": f"encontre {content}"
                    }
                ]
            })
            )
            
            temp = response.json().get('choices')[0].get('message').get('content')
            
            if 'False' not in temp:
                return json.loads(temp)
            
            raise Exception(f'its not a region') 
        except Exception as e:
            print(f'\n\nerro filter spots\n{e}')
            return    