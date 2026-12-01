import pytest
from model import Question


def test_create_question():
    question = Question(title='q1')
    assert question.id != None

def test_create_multiple_questions():
    question1 = Question(title='q1')
    question2 = Question(title='q2')
    assert question1.id != question2.id

def test_create_question_with_invalid_title():
    with pytest.raises(Exception):
        Question(title='')
    with pytest.raises(Exception):
        Question(title='a'*201)
    with pytest.raises(Exception):
        Question(title='a'*500)

def test_create_question_with_valid_points():
    question = Question(title='q1', points=1)
    assert question.points == 1
    question = Question(title='q1', points=100)
    assert question.points == 100

def test_create_choice():
    question = Question(title='q1')
    
    question.add_choice('a', False)

    choice = question.choices[0]
    assert len(question.choices) == 1
    assert choice.text == 'a'
    assert not choice.is_correct

def test_choices_receive_sequential_ids_starting_at_one():
    question = Question(title='q1')

    first = question.add_choice('a')
    second = question.add_choice('b')

    assert first.id == 1
    assert second.id == 2

def test_remove_choice_by_id_keeps_the_other_choices():
    question = Question(title='q1')
    question.add_choice('a')
    kept = question.add_choice('b')

    question.remove_choice_by_id(1)

    assert question.choices == [kept]

def test_remove_choice_with_unknown_id_raises():
    question = Question(title='q1')
    question.add_choice('a')

    with pytest.raises(Exception):
        question.remove_choice_by_id(99)

def test_remove_all_choices_leaves_question_without_choices():
    question = Question(title='q1')
    question.add_choice('a')
    question.add_choice('b')

    question.remove_all_choices()

    assert question.choices == []

def test_set_correct_choices_marks_only_the_given_choices():
    question = Question(title='q1')
    question.add_choice('a')
    question.add_choice('b')

    question.set_correct_choices([2])

    assert [choice.is_correct for choice in question.choices] == [False, True]

def test_set_correct_choices_with_unknown_id_raises():
    question = Question(title='q1')
    question.add_choice('a')

    with pytest.raises(Exception):
        question.set_correct_choices([42])

def test_correct_selected_choices_returns_only_correct_selections():
    question = Question(title='q1', max_selections=2)
    question.add_choice('a', is_correct=True)
    question.add_choice('b', is_correct=False)

    assert question.correct_selected_choices([1, 2]) == [1]

def test_selecting_more_choices_than_allowed_raises():
    question = Question(title='q1', max_selections=1)
    question.add_choice('a')
    question.add_choice('b')

    with pytest.raises(Exception):
        question.correct_selected_choices([1, 2])

def test_create_question_with_points_out_of_range_raises():
    with pytest.raises(Exception):
        Question(title='q1', points=0)
    with pytest.raises(Exception):
        Question(title='q1', points=101)

def test_add_choice_with_empty_text_raises():
    question = Question(title='q1')

    with pytest.raises(Exception):
        question.add_choice('')


@pytest.fixture
def multiple_choice_question():
    question = Question(title='Which are prime numbers?', max_selections=2)
    question.add_choice('2', is_correct=True)
    question.add_choice('3', is_correct=True)
    question.add_choice('4', is_correct=False)
    return question

def test_selecting_only_correct_choices_returns_all_of_them(multiple_choice_question):
    assert multiple_choice_question.correct_selected_choices([1, 2]) == [1, 2]

def test_selecting_a_wrong_choice_returns_no_correct_ids(multiple_choice_question):
    assert multiple_choice_question.correct_selected_choices([3]) == []

def test_removed_correct_choice_is_no_longer_counted(multiple_choice_question):
    multiple_choice_question.remove_choice_by_id(1)

    assert multiple_choice_question.correct_selected_choices([2, 3]) == [2]
