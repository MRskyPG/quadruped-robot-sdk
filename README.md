# Реализация окружения для экспериментов с четырехногими роботами

Данный проект представляет собой фреймворк для тестирования управления четырехногими роботами 
и запуска разных сцен.

---
#### Цель проекта:
- Реализовать окружение для работы с робособаками
#### Задачи:
- Найти модель четырехногого робота
- Сконструировать сцены для тестирования
- Реализовать управление
- Оформить в классовую архитектуру для дальнейшего расширения проекта
- Тестировать

---
### Стек проекта:
- Python
- MuJoCo
---
### Проект содержит

- Робот Google Barkour vB ([assets](assets), [barkour_vb.xml](barkour_vb.xml), [barkour_vb_rev_1_0_head_straight.urdf](barkour_vb_rev_1_0_head_straight.urdf));
- Управление на основе PD-регулятора с управлением клавишами [barkour_pd.py](control/barkour_pd.py);
- Прыгающая конфигурация [barkour_jump.py](control/barkour_jump.py);
- Сцены с неровностями [scene_MR.xml](scene_MR.xml) и полосой препятствий [scene_KV.xml](scene_KV.xml);
- Сбор и отображение метрик [metrics](metrics.py);
- Файл выбора конфигурации [configuration.py](configuration.py);
- Файл запуска [main.py](main.py)

---

### Установка:
1. Создать виртуальное окружение Python **venv**
```shell
python -m venv venv
```
2. Войти в **venv**  
Windows:
```shell
.\venv\Scripts\Activate.ps1
```
Linux:
```shell
source venv/bin/activate
```
3. Установить библиотеки
```shell
pip install -r requirements.txt
```
4. Запустить
```shell
python -m main
```
---

##### Клавиши движения:
```shell
Клавиша	                    Действие
↑ (стрелка вверх)	    Идти вперёд
↓ (стрелка вниз)	    Идти назад
← (стрелка влево)	    Поворот влево
→ (стрелка вправо)	    Поворот вправо
O	                    Стоп (обнуление команд)
P	                    Пауза симуляции
U	                    Увеличить частоту шага
J	                    Уменьшить частоту шага
```
---
### Архитектура управления
1. PD-контроллер позы: Каждый сустав удерживается с помощью PD-регулятора  

2. Генерация походки: Походка основана на синусоидальной фазе.  

3. Управление суставами. Для каждой ноги:
- Hip - движение вперёд / назад
- Knee - подъём стопы за счет сгиба колена
- Abduction - боковое движение ноги  

Индексы актуаторов. Соответствие актуаторов в модели:
- 0  abduction_front_left  
- 1  hip_front_left
- 2  knee_front_left
-
- 3  abduction_hind_left
- 4  hip_hind_left
- 5  knee_hind_left
- 
- 6  abduction_front_right
- 7  hip_front_right
- 8  knee_front_right
-
- 9  abduction_hind_right
- 10 hip_hind_right
- 11 knee_hind_right

---
### Добавление роботов и сцен
Для добавления в [main.py](main.py) расширить список роботов (названия) и сцен (файлы):
```python
robots = ["barkour_vb_pd", "barkour_vb_jump", ...]
scenes_barkour = ["scene_MR.xml", "scene_KV.xml", ...]
```

Создать другие объекты классов управления роботом:
```python
if robot_num == 1:
    robot = BarkourPD()
elif robot_num == 2:
    robot = BarkourJump()
<...>
```


---
### Результаты
**Прыгающий робот**:  

![vb_jump](images/vb_jump.gif)  
График с метриками:  
![jump_graph](images/jump_graph.png)  

**Шагающий робот**:  
![vb_step1](images/vb_step1.gif)  
График с метриками:  
![step_graph](images/step_graph.png)  
**Другая сцена**:  
![vb_step2](images/vb_step2.gif)  


---
### Лицензия
Проект содержит модель робота Google Barkour vB.  
Авторские права принадлежат **DeepMind Technologies Limited**, 2023 г.  
Директория с файлами [assets](assets) и файлы [barkour_vb.xml](barkour_vb.xml), [barkour_vb_rev_1_0_head_straight.urdf](barkour_vb_rev_1_0_head_straight.urdf) 
находятся под лицензией [ Apache-2.0 License](LICENSE).  
Источник: <a href="https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_barkour_vb">google_barkour_vb</a>

Изменения в файлы сцен (расстановка препятствий), карта неровности field_MR.png, написание контроллеров для робота, 
реализация классов конфигурации, метрик, основного модуля выполнено авторами:
- Михаил Рогальский
- Артемий Шидловский
- Константин Воронцов  

**Университет ИТМО, 2026 г.**
