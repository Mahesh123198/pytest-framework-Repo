import pytest
from src.accumator import Accumator
from login_infopage import add
def test_one_plus_one():
    assert 1+1==2
def test_add_fun():
    assert add(1,2,3)


@pytest.mark.parametrize("a,b,result", [
    (1, 2, 3),
    (2, 3, 5),
    (5, 5, 10),
    (1,2,3)
])
def test_add(a, b, result):
    assert a + b== result



def test_one_unit_test(accum):
    accum.add()
    assert accum._count==1

def test_one_to_two(accum):
    accum.add(2)
    assert accum._count==2

def test_one_to_failed(accum):
    with pytest.raises(TypeError, match="Expected int"):
        accum.add("ABC")
#different seniario................
# def test_one_not_read_directly_count(accum):
#     with pytest.raises(AssertionError,match=r"could not read directly count value in count method"):
#         accum.count=10

    
    





