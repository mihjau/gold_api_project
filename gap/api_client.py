import requests
from gap.config import API_KEY, API_URL



def fetch_all_pages(pages, limit, API_KEY):
    headers = {
    "x-access-token": API_KEY,
    "Accept": "application/json"
}
    all_data = []
    for i in range(pages):
        query_params ={
            'limit': limit,
            'page': i 
        }


        

        try:
                response = requests.get(
                    API_URL,
                    headers=headers,
                    params=query_params
                    )
        
                response.raise_for_status()
        
                data = response.json()

                all_data.append(data)
        
        except requests.exceptions.HTTPError as http_err:
                print(f"HTTP error occurred: {http_err}")
        
        except Exception as err:
                print(f"Other error occurred: {err}")
        
    return all_data
        
        
if __name__ == "__main__":

    data = fetch_all_pages(
        pages=args.pages,
        limit=args.limit,
        API_KEY=API_KEY
    )

    print(data)




