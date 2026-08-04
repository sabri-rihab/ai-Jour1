# $score = 14;
# if ($score >= 10) {
#     echo "Admis";
# } else {
#     echo "Recalé";
# }
# → Python : fonction check_score(score: int) -> str

def check_score(score:int)->str:
    if score >= 10:
        return "Admis"
    else:
        return "Recalé"


def sum_prices(prices: list)->int:
    total = 0
    for price in prices:
        total += price
    return total

def describe_user(user: dict) -> str:
    return f"{user['name']} lives in {user['city']}"

def filer(numbers):
    positive = [x for x in numbers if x >= 0]
    return positive

def count_words(words: list) -> dict:
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts

score = 1
prices = [10,200,22,1.5]
user = {'name': 'khadija', 'age':22, 'city': 'Rabat'}
numbers = [1, -2, -3, 10, -16, 0]
words = ['chat', 'chien', 'chat', 'oiseau', 'chien', 'chat']

# print(check_score(score))
# print(sum_prices(prices))
# print(describe_user(user))
# print(filer(numbers))
print(count_words(words))