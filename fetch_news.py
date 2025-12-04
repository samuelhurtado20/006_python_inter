def fetch_news(api_name, **kwargs):
    """
    Función flexible para conectar con la API.
    """
    base_config = {"timeout": 10, "retries": 3}

    # Combina la configuración base con los kwargs
    config = {**base_config, **kwargs}

    api_clients = {
        "NewsAPI": "NewsAPI_client_instance",  # Simulación
        "Guardian": "Guardian_client_instance",  # Simulación
    }

    client = api_clients.get(api_name)

    if client:
        print(f"Conectando a {api_name} con configuración: {config}")
        # Aquí iría la lógica real para llamar al cliente con la configuración
        return f"Resultado de {client} con {config}"
    else:
        return "API no reconocida"


# Ejemplo de uso
print(fetch_news("NewsAPI", query="Python", language="es", country="co"))
print(fetch_news("Guardian", section="technology", from_date="2023-01-01"))
