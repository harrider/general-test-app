from apirequests import customrequests


USER_PASSWORD = "securepassword123"


if __name__ == "__main__":
    response = customrequests.custom_get(
        location="totally/secure/endpoint",
        auth=USER_PASSWORD
    )

    print(f'Response was: "{response}"')