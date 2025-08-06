from google.cloud import secretmanager

SECRET_NAME = "temp-secret-aman"

def access_secret_value(project_id, secret_id):
    client = secretmanager.SecretManagerServiceClient()
    name = f"projects/{project_id}/secrets/{secret_id}/versions/latest"

    try:
        response = client.access_secret_version(request={"name": name})
        secret_value = response.payload.data.decode("UTF-8")
        print(f"\nValue of secret '{secret_id}': {secret_value}")
    except Exception as e:
        print(f"\nError accessing secret '{secret_id}': {e}")

if __name__ == "__main__":
    project_id = "487929050142"
    secret_id = SECRET_NAME

    access_secret_value(project_id, secret_id)
