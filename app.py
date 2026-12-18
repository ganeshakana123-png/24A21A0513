from flask import Flask,jsonify
import os
app=Flask(_name_)
products=[
    {"id":1,"name":"Rice","price":60},
    {"id":2,"name":"Milk","price":30},
    {"id":3,"name":"Sugar","price":45},
    {"id":4,"name":"Tomatoes","price":40},
    {"id":5,"name":"Potatoes","price":35}
]
cart=[]
orders=[]
#Home page
@app.route("/")
def home():
    return " " "
    <h1>ONLINE GROCERY DELEVERY</h1>
    <H2>wELCOME TO GROCERY STROE</h2>
    <p>Python flask cloud application</p>
    <a href="/products">view products</a><br><br>
    <a href="/cart">view cart</a><br><br>
    <a href="/orders">place order</a>
    " " "
#view products
@app.route("/cart")
def add_cart():

    