from Student import *

def setup_function():
    students.clear()

def test_add_student():
    assert add_student(1, "Aditi")

def test_duplicate():
    add_student(1, "Aditi")
    assert not add_student(1, "Rahul")

def test_remove():
    add_student(1, "Aditi")
    assert remove_student(1)

def test_remove_fail():
    assert not remove_student(2)

def test_search():
    add_student(1, "Aditi")
    assert search_student(1) == "Aditi"

def test_search_fail():
    assert search_student(10) is None

def test_update():
    add_student(1, "Aditi")
    assert update_student(1, "Ananya")

def test_update_name():
    add_student(1, "Aditi")
    update_student(1, "Ananya")
    assert search_student(1) == "Ananya"

def test_update_fail():
    assert not update_student(2, "ABC")

def test_multiple():
    add_student(1, "A")
    add_student(2, "B")
    assert search_student(2) == "B"