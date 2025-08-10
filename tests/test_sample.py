from exercises.sample import fizzbuzz

def test_fizzbuzz_basic():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]

def test_fizzbuzz_15():
    out = fizzbuzz(15)
    assert out[2] == "Fizz"
    assert out[4] == "Buzz"
    assert out[14] == "FizzBuzz"
