from flask import Blueprint, make_response, jsonify, request


from . import db_session
from .news import News

blueprint = Blueprint("news_api", __name__)


@blueprint.route("/api/news", methods=["GET"])
def get_all_news():
    db_sess = db_session.create_session()
    news = db_sess.query(News).all()
    return jsonify({"news": [i.to_dict(only=["title", "content", "user.name"]) for i in news]})


@blueprint.route("/api/news", methods=["POST"])
def add_news():

    return "add_news"


@blueprint.route("/api/news/<int:news_id>", methods=["GET"])
def get_one_news(news_id):
    db_sess = db_session.create_session()
    news = db_sess.query(News).filter(News.id == news_id).first()
    if not news:
        return make_response(jsonify({"Error": "not found"}), 404)
    return jsonify({"news": news.to_dict(only=["title", "content", "user.name"])})


@blueprint.route("/api/news/<int:news_id>", methods=["DELETE"])
def delete_news():
    return "delete_news"


@blueprint.route("/api/news/<int:news_id>", methods=["PUT"])
def update_news():
    return "update_news"
