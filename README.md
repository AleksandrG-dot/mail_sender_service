# Mail Sender Service (MSS)  
Сервис управления рассылками

### Запуск рассылок через командную строку
Будут обработаны только активные заявки со статусом "Запущена" и с датой завершения не поздне текущей даты.  
Для запуска вызовите команду   
`python manage.py send_mailing`


### Наполнение данными
Добавление пользователей !!!Включая администратора  
(admin@skystore.ru, user1@skystore.ru, user2@skystore.ru, manager1@skystore.ru) PASS: 123qwe  
`python manage.py add_users`  

Создать суперпользователя с LOGIN: admin@skystore.ru PASS: 123qwe  
`python manage.py createadmin`
