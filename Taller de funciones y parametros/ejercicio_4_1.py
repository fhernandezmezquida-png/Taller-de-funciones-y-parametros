def inicializar_db(host, puerto, db_name, usuario, password):
    return (f"Conectando a {db_name}@{host}:{puerto} "
            f"como '{usuario}' (password oculta)")


if __name__ == "__main__":
    config = {
        "host": "cluster-db.internal",
        "puerto": 5432,
        "db_name": "production_v2",
        "usuario": "app_user",
        "password": "S3cur3P@ss!",
    }

    print(inicializar_db(**config))
