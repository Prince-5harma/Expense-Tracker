Create Database if not exists expense_tracker;
Use expense_tracker;
Create table if not exists expenses(
    id int auto_increment primary key,
    _date date not null,
    category varchar(50) not null,
    amount decimal(10,2) not null,
    payment_mode varchar(255) not null,
    created_at Timestamp default current_timestamp 
);

