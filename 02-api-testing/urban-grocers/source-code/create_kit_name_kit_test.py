import data
import sender_stand_request


def get_kit_body(name):
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body


def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body.copy())
    return response.json()["authToken"]


def positive_assert(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert response.status_code == 201, (
        f"{response.text}\nURL: {response.url}\n"
        f"Body: {response.request.body}"
    )
    assert response.json()["name"] == kit_body["name"]


def negative_assert_code_400(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert response.status_code == 400


def test_create_kit_name_1_char():
    positive_assert(get_kit_body("a"))


def test_create_kit_name_511_chars():
    name_511 = "Abcd" + "abcd" * 63 + "Abcd" + "abcd" * 62 + "abC"
    positive_assert(get_kit_body(name_511))


def test_create_kit_name_0_chars():
    negative_assert_code_400(get_kit_body(""))


def test_create_kit_name_512_chars():
    name_512 = "Abcd" + "abcd" * 63 + "Abcd" + "abcd" * 62 + "abcD"
    negative_assert_code_400(get_kit_body(name_512))


def test_create_kit_name_special_characters():
    positive_assert(get_kit_body('"№%@",'))


def test_create_kit_name_with_spaces():
    positive_assert(get_kit_body(" A Aaa "))


def test_create_kit_name_numbers():
    positive_assert(get_kit_body("123"))


def test_create_kit_name_missing():
    kit_body = data.kit_body.copy()
    kit_body.pop("name")
    negative_assert_code_400(kit_body)


def test_create_kit_name_number_type():
    negative_assert_code_400(get_kit_body(123))
