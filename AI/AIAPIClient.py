import requests
import json

class AIAPIClient:
    def __init__(self, api_key, base_url, model_name):
        self.api_key = api_key
        self.base_url = base_url
        self.model_name = model_name
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
    
    def generate_response(self, prompt, max_tokens=1000, temperature=0.7, top_p=0.95):
        """生成AI响应"""
        try:
            payload = {
                "model": self.model_name,
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "max_tokens": max_tokens,
                "temperature": temperature,
                "top_p": top_p
            }
            
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            response.raise_for_status()
            result = response.json()
            
            if "choices" in result and len(result["choices"]) > 0:
                return result["choices"][0]["message"]["content"].strip()
            else:
                return ""
        
        except requests.exceptions.RequestException as e:
            print(f"API请求错误: {e}")
            return ""
        except json.JSONDecodeError as e:
            print(f"响应解析错误: {e}")
            return ""
        except KeyError as e:
            print(f"响应格式错误: {e}")
            return ""
    
    def set_api_key(self, api_key):
        """设置API密钥"""
        self.api_key = api_key
        self.headers["Authorization"] = f"Bearer {api_key}"
    
    def set_model_name(self, model_name):
        """设置模型名称"""
        self.model_name = model_name
    
    def set_base_url(self, base_url):
        """设置API基础URL"""
        self.base_url = base_url
