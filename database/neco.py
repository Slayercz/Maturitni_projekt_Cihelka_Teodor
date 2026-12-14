from pripojeni import *
import mysql.connector


mydb = mysql.connector.connect(
    host = HOST
    ,user = USER
    ,password = PASSWORD
    ,database = DATABASE
)
mycursor = mydb.cursor()

mycursor.execute("""CREATE TABLE users(
    id int PRIMARY KEY AUTO_INCREMENT,
    username varchar(10) NOT NULL UNIQUE,
    password varchar(255) NOT NULL
)""") 


mycursor.execute("""CREATE TABLE scores(
    id int PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    score int NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
)""") 
