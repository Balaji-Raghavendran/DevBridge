
use dev_bridge;

CREATE TABLE users(
    id INT auto_increment primary key,
    name varchar(255) not null,
    email varchar(255) not null unique,
    password varchar(255) not null,
    role enum('employee','admin') default 'employee',
    created_at timestamp default current_timestamp
);