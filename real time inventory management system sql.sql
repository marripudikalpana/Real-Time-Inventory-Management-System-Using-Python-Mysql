create database django25;
use django25; 
create table items1(
 id int  PRIMARY KEY,
 name VARCHAR(50),
 cost INT,
 price INT,
 profit INT DEFAULT 0
);
create table user(
 id INT  PRIMARY KEY,
 username VARCHAR(50)
);
create table sale(
 id INT  PRIMARY KEY,
 item_name VARCHAR(50),
 quantity INT,
 bill INT
);
create table inventory(
 id int primary key,
 item_name varchar(50),
 quantity int,
 cost_price int,
 selling_price int);
 
 insert into items1 values
 (1,'tomato',30,40,0),
 (2,'brinjal',50,60,0),
 (3,'carrot',40,50,0),
 (4,'green chilli',35,55,0),
 (5,'cucumber',35,50,0);
 
 select * from items1;
 insert into user values
 (1,'kalpana'),
 (2,'revathi'),
 (3,'anjali'),
 (4,'vyshu'),
 (5,'amrutha');
 
 select * from user;
 use django25;
 select * from items1;
insert into sale values
(1,'tomato',30,0),
(2,'brinjal',20,0),
(3,'carrot',15,0),
(4,'green chilli',25,0),
(5,'cucumber',10,0);
select * from sale;
drop table user;
drop table sale;
drop table item1;
drop table items1;
drop table inventory;
 create table items2(
 id int  PRIMARY KEY,
 name VARCHAR(50),
 cost INT,
 price INT,
 profit INT DEFAULT 0
);
select * from items2;
create table user2(
 id INT  PRIMARY KEY,
 username VARCHAR(50)
);
select * from user2;
create table sales2(
 id INT  PRIMARY KEY,
 item_name VARCHAR(50),
 quantity INT,
 bill INT
);
select * from sales2;
create table inventory2(
 id int primary key,
 item_name varchar(50),
 quantity int,
 cost_price int,
 selling_price int);
 select * from inventory2;
 drop table item2;
 use django25;
 drop table items2;
 drop table users2;
 drop table user2;
 drop table sales2;
 drop table inventory2;
 create table owner(
 id int primary key,
 name varchar(50),
 cost_price int,
 selling_price int,
 profit INT DEFAULT 0,
 );
 create table owner(
 id int  PRIMARY KEY,
 name VARCHAR(50),
 cost_price INT,
 selling_price INT,
 profit INT DEFAULT 0
);
select * from owner;
 create table user(
 id int  PRIMARY KEY,
 username VARCHAR(50),
 item_name VARCHAR(50),
 quantity int,
 bill int
);
select * from owner;
select * from user;
use django25;
select * from items;

create database vegetable_store;


use vegetable_store;

CREATE TABLE vegetables (
    veg_id INT AUTO_INCREMENT PRIMARY KEY,
    veg_name VARCHAR(50) UNIQUE,
    quantity INT,
    cost_price INT,
    selling_price INT
);


CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    mobile VARCHAR(10)
);


CREATE TABLE cart (
    cart_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    veg_id INT,
    quantity INT,
    total_price INT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (veg_id) REFERENCES vegetables(veg_id)
);

desc vegetables;
desc customers;
desc cart;
select * from vegetables;
select * from cart;
select*from customers;

update vegetables set quantity=100 where veg_id=10;
INSERT INTO vegetables (veg_name, quantity, cost_price, selling_price) VALUES
('mirchi',150,100,120),
('tomata',80,25,40),
('potato',30,90,120),
('brinjal',60,220,300),
('kukumber',60,80,120),
('onion',40,90,150),
('sweet potato',120,75,110),
('beans',70,60,80),
('capsicum',60,70,120),
('carrot',100,85,120);
select * from vegetables;

 
