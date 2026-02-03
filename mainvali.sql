use login;
create table reg_table(
	Roll_no varchar(255),
    username varchar(255),
    password varchar(255),
    voted varchar(255)
    );
DROP TABLE reg_table;
SELECT * FROM reg_table;

select count(Roll_no) from reg_table where voted='121A3038';

ALTER TABLE reg_table 
add voted varchar(255);

select count(voted) from reg_table group by voted;

create table candidate_table(
	Roll_no varchar(255) primary key,
    Name varchar(255),
    position varchar(255),
    description varchar(255),
    photo blob(1024)
    );
 DROP TABLE candidate_table;
SELECT * FROM candidate_table;   
create table class_data(
	Roll_no varchar(255) primary key,
    Name varchar(255)
    );
DROP TABLE class_data;
SELECT * FROM class_data;