#import pytest

from pages.post_api_page import PostsApi
from utils.logger_utils import logger
import logging
import pytest_check as check


api = PostsApi()


def test_get_one_post():
    logging.info("SE INICIA EL COMANDO PARA UN POSTEO EN LA URL")

    
    response = api.get_one_post(1)

    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    body = response.json()
    check.equal(
        body["id"],
        1,
        "El ID NO COINCIDE"
    )

def test_posts():
    logging.info("Se obtiene todos los posteos de la URL")

    response = api.get_posts()

    check.equal(
        response.status_code,
        200,
        "STATUS ERRONEO"
    )

    posts= response.json()

    check.is_true(
        len(posts) > 0 ,
        "No se obtuvieron posts"
    )

    check.is_true(
        isinstance(posts, list), 
        "La respuesta no es una lista"
    )

def test_create_posts(posts_data):

    logging.info("Creando posts")

    response =api.create_posts(
        posts_data["title"],
        posts_data["body"],
        posts_data["userId"]
    )

    check.equal(
        response.status_code,
        201,
        "NO SE CREO EL POSTS"
    )

