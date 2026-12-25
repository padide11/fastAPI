import requests

def get_all_items():
    url = f"http://127.0.0.1:8000/getall"
    response = requests.get(url)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return f"output : {response}"


def add_item(new_item):
    url = f"http://127.0.0.1:8000/add-item/{new_item}"
    response = requests.post(url)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return response

def add_item_by_index(index, new_item):
    url = f"http://127.0.0.1:8000/add-item-byindex/?index={index}&new_item={new_item}"
    #params = {
    #    "index" : index,
    #   "new_item" : new_item
    #    }

    response = requests.post(url)

    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        return response




if __name__ == "__main__":
    #print(get_all_items())
    #print(add_item(900))
    print(add_item_by_index(3, 6543))