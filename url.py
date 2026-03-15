class URL:
    BASE_URL = "https://qa-scooter.praktikum-services.ru/"
    
    CREATE_COURIER_ENDPOINT = f"{BASE_URL}api/v1/courier"  # POST
    LOGIN_COURIER_ENDPOINT = f"{BASE_URL}api/v1/courier/login"  # POST
    DELETE_COURIER_ENDPOINT = f"{BASE_URL}api/v1/courier/"  # DELETE

    CREATE_ORDER_ENDPOINT = f"{BASE_URL}api/v1/orders"  # POST
    LIST_ORDER_ENDPOINT = f"{BASE_URL}api/v1/orders"  # GET
    CANCEL_ORDER_ENDPOINT = f"{BASE_URL}api/v1/orders/cancel"  # PUT
    ACCEPT_ORDER_ENDPOINT = f"{BASE_URL}api/v1/orders/accept"  # PUT
    GET_ORDER_BY_TRACK_ENDPOINT = f"{BASE_URL}api/v1/orders/track"  # GET
