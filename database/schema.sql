
use dev_bridge;

CREATE TABLE users(
    id INT auto_increment primary key,
    name varchar(255) not null,
    email varchar(255) not null unique,
    password varchar(255) not null,
    role enum('employee','admin') default 'employee',
    created_at timestamp default current_timestamp
);

create table issues(
id int auto_increment primary key,
user_id int not null,
title varchar(255) not null,
description text not null,
error_message text not null,
code_snippet text,
category varchar(50) not null,
technology varchar(50) not null,
status enum('open','resolved') default 'open',
created_at timestamp default current_timestamp,
foreign key (user_id) references users(id)
);

create table solutions(
id int auto_increment primary key,
issue_id int not null,
user_id int not null,
description text not null,
is_verified boolean default false,
created_at timestamp default current_timestamp,
foreign key (issue_id) references issues(id),
foreign key (user_id) references users(id)
);

create table comments(
id int auto_increment primary key,
issue_id int not null,
user_id int not null,
comment_text text not null,
created_at timestamp default current_timestamp,
foreign key (issue_id) references issues(id),
foreign key (user_id) references users(id)
);

CREATE TABLE upvotes(
    id INT auto_increment primary key,
    solution_id INT not null,
    users_id INT not null,
    created_at timestamp default current_timestamp,
    foreign key (solution_id) references solutions(id),
    foreign key (users_id) references users(id),
    unique (solution_id,users_id)
);





