import re
import string


def count_vowels(text: str) -> int:
    vowels = "aeiouyAEIOUYаеёиоуыэюяАЕЁИОУЫЭЮЯ"
    count = 0
    for c in text:
        if c in vowels:
            count += 1
    return count


def find_common_elements(list1: list, list2: list) -> list:
    list2_set = set(list2) # для более быстрого просмотра O(1)
    seen = set()
    result = []
    for item in list1:
        if item in list2_set and item not in seen:
            seen.add(item)
            result.append(item)
    return result

def is_prime(n: int):
    if not isinstance(n, int):
        return False
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def is_pangram(text: str):
    letters = set(re.findall(r"[a-z]", text.lower()))
    return len(letters) == 26

def group_by_length(words: list) -> dict:
    result = dict()
    for word in words:
        result.setdefault(len(word), []).append(word)
    return result

def compress_string(text: str):
    result = ""
    if(len(text) == 0):
        return ""
    count = 1
    for i in  range(1, len(text)):
        if text[i]==text[i-1]: 
            count += 1
        else:
            result += str(count) + text[i-1]
            count = 1
    result += str(count) + text[i-1]
    if len(result) > len(text):
        result = text
    return result

def is_strong_password(password: str) -> bool:
    if not isinstance(password, str):
        return False
    if  len(password) < 8:
        return False

    spec_symbols = "!@#$%^&*"
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(ch in spec_symbols for ch in password)

    if has_upper and has_lower and has_digit and has_special:
        return True
    return False

def flatten_list(list_: list) -> list:
    result = []
    for item in list_:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result

def word_frequency(text: str) -> dict:
    if text is None:
        return None

    freq = {}
    for word in text.split():
        word = word.strip(string.punctuation).lower()
        if word:
            freq[word] = freq.get(word, 0) + 1
    return freq

def divide_elements(numbers: list, divisor) -> list:
    if divisor == 0:
        raise ValueError("Делить на ноль нельзя, только предел искать")
    result = []
    for item in numbers:
        result.append(item / divisor)
    return result