import os
import tweepy
from textblob import TextBlob
from flask import Flask, render_template, request

app = Flask(__name__)