# Лабораторна робота №2
## Практичне закріплення основ програмування на Python

### Мета
- Закріпити знання про змінні, типи даних та операції над ними в Python
- Використовувати умовні оператори та цикли
- Ознайомитися з Git та GitHub (створення гілок, коміти, злиття)

### Структура
- data_types/ — задачі з типами даних
- conditions_loops/ — задачі з умовами та циклами

### Git Workflow
1. Створювати окремі гілки для кожної групи задач:
git checkout -b feature/data-types
git checkout -b feature/conditions-loops
2. Додавати зміни:
git add .
git commit -m "Додано задачі ..."
3. Відправка на GitHub:
git push origin feature/data-types
4. Злиття з main:
git checkout main
git pull origin main
git merge feature/data-types
git push origin main
