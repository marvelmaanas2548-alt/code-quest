"""
CodeQuest – A gamified Python coding learning platform.
Built with Flask. Learn coding through fun, interactive challenges.
"""

from flask import Flask, render_template, request, jsonify
import subprocess
import sys
import os
import tempfile
import json

app = Flask(__name__)

# ──────────────────────────────────────────────────────────────────────
# Challenge Data – 21 challenges across 3 difficulty levels
# ──────────────────────────────────────────────────────────────────────

CHALLENGES = [
    # ═══════════════════════ BEGINNER (10 XP each) ═══════════════════════
    {
        "id": 1,
        "title": "Hello, World!",
        "description": "Every coder's journey starts here! Write a program that prints <code>Hello, World!</code> to the console.",
        "difficulty": "beginner",
        "topic": "basics",
        "xp": 10,
        "starter_code": "# Your first Python program!\n# Print \"Hello, World!\" to the console\n\n",
        "test_code": "",
        "expected_output": "Hello, World!",
        "hints": [
            "Use the <code>print()</code> function",
            "Make sure to include the comma and exclamation mark"
        ]
    },
    {
        "id": 2,
        "title": "Sum of Two",
        "description": "Write a function <code>add(a, b)</code> that returns the sum of two numbers.",
        "difficulty": "beginner",
        "topic": "functions",
        "xp": 10,
        "starter_code": "def add(a, b):\n    # Return the sum of a and b\n    pass\n",
        "test_code": "print(add(3, 5))\nprint(add(-1, 1))\nprint(add(0, 0))",
        "expected_output": "8\n0\n0",
        "hints": [
            "Use the <code>+</code> operator",
            "Don't forget to <code>return</code> the result, not print it"
        ]
    },
    {
        "id": 3,
        "title": "Even or Odd",
        "description": "Write a function <code>even_or_odd(n)</code> that returns <code>'Even'</code> if the number is even, and <code>'Odd'</code> if it's odd.",
        "difficulty": "beginner",
        "topic": "logic",
        "xp": 10,
        "starter_code": "def even_or_odd(n):\n    # Return 'Even' or 'Odd'\n    pass\n",
        "test_code": "print(even_or_odd(4))\nprint(even_or_odd(7))\nprint(even_or_odd(0))",
        "expected_output": "Even\nOdd\nEven",
        "hints": [
            "Use the modulo operator <code>%</code>",
            "A number is even if <code>n % 2 == 0</code>"
        ]
    },
    {
        "id": 4,
        "title": "Maximum of Three",
        "description": "Write a function <code>max_of_three(a, b, c)</code> that returns the largest of three numbers.",
        "difficulty": "beginner",
        "topic": "logic",
        "xp": 10,
        "starter_code": "def max_of_three(a, b, c):\n    # Return the largest number\n    pass\n",
        "test_code": "print(max_of_three(1, 2, 3))\nprint(max_of_three(10, 5, 8))\nprint(max_of_three(-1, -5, -3))",
        "expected_output": "3\n10\n-1",
        "hints": [
            "You can use Python's built-in <code>max()</code> function",
            "Or use <code>if/elif/else</code> to compare"
        ]
    },
    {
        "id": 5,
        "title": "String Length",
        "description": "Write a function <code>string_length(s)</code> that returns the length of a string <strong>without</strong> using the built-in <code>len()</code> function.",
        "difficulty": "beginner",
        "topic": "strings",
        "xp": 10,
        "starter_code": "def string_length(s):\n    # Count characters without using len()\n    pass\n",
        "test_code": "print(string_length('hello'))\nprint(string_length(''))\nprint(string_length('Python'))",
        "expected_output": "5\n0\n6",
        "hints": [
            "Use a <code>for</code> loop to count each character",
            "Initialize a counter variable to 0"
        ]
    },
    {
        "id": 6,
        "title": "Reverse a String",
        "description": "Write a function <code>reverse_string(s)</code> that returns the reversed version of a string.",
        "difficulty": "beginner",
        "topic": "strings",
        "xp": 10,
        "starter_code": "def reverse_string(s):\n    # Return the reversed string\n    pass\n",
        "test_code": "print(reverse_string('hello'))\nprint(reverse_string('Python'))\nprint(reverse_string('a'))",
        "expected_output": "olleh\nnohtyP\na",
        "hints": [
            "Try using string slicing: <code>s[::-1]</code>",
            "Or build a new string character by character in reverse"
        ]
    },
    {
        "id": 7,
        "title": "Temperature Converter",
        "description": "Write a function <code>celsius_to_fahrenheit(c)</code> that converts Celsius to Fahrenheit.<br>Formula: <code>F = C × 9/5 + 32</code>",
        "difficulty": "beginner",
        "topic": "basics",
        "xp": 10,
        "starter_code": "def celsius_to_fahrenheit(c):\n    # Convert Celsius to Fahrenheit\n    pass\n",
        "test_code": "print(celsius_to_fahrenheit(0))\nprint(celsius_to_fahrenheit(100))\nprint(celsius_to_fahrenheit(37))",
        "expected_output": "32.0\n212.0\n98.6",
        "hints": [
            "Use the formula: <code>F = C * 9/5 + 32</code>",
            "Python's <code>/</code> operator returns a float by default"
        ]
    },

    # ═══════════════════ INTERMEDIATE (25 XP each) ═══════════════════
    {
        "id": 8,
        "title": "FizzBuzz",
        "description": "Write a function <code>fizzbuzz(n)</code> that prints numbers from 1 to n.<br>For multiples of 3 → print <code>'Fizz'</code><br>For multiples of 5 → print <code>'Buzz'</code><br>For multiples of both → print <code>'FizzBuzz'</code>",
        "difficulty": "intermediate",
        "topic": "loops",
        "xp": 25,
        "starter_code": "def fizzbuzz(n):\n    # Print FizzBuzz from 1 to n\n    pass\n",
        "test_code": "fizzbuzz(15)",
        "expected_output": "1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz",
        "hints": [
            "Check divisibility by both 3 AND 5 first",
            "Use the modulo operator <code>%</code>"
        ]
    },
    {
        "id": 9,
        "title": "Palindrome Check",
        "description": "Write a function <code>is_palindrome(s)</code> that returns <code>True</code> if the string reads the same forwards and backwards. Ignore case.",
        "difficulty": "intermediate",
        "topic": "strings",
        "xp": 25,
        "starter_code": "def is_palindrome(s):\n    # Check if string is a palindrome (case-insensitive)\n    pass\n",
        "test_code": "print(is_palindrome('racecar'))\nprint(is_palindrome('hello'))\nprint(is_palindrome('Madam'))",
        "expected_output": "True\nFalse\nTrue",
        "hints": [
            "Convert to lowercase first with <code>.lower()</code>",
            "Compare the string with its reverse"
        ]
    },
    {
        "id": 10,
        "title": "Factorial",
        "description": "Write a function <code>factorial(n)</code> that returns the factorial of a non-negative integer n.<br>Remember: <code>0! = 1</code>",
        "difficulty": "intermediate",
        "topic": "functions",
        "xp": 25,
        "starter_code": "def factorial(n):\n    # Calculate n!\n    pass\n",
        "test_code": "print(factorial(0))\nprint(factorial(5))\nprint(factorial(10))",
        "expected_output": "1\n120\n3628800",
        "hints": [
            "You can solve this with a loop or recursion",
            "Base case: <code>factorial(0) = 1</code>"
        ]
    },
    {
        "id": 11,
        "title": "Fibonacci Sequence",
        "description": "Write a function <code>fibonacci(n)</code> that returns a list of the first <code>n</code> Fibonacci numbers. The sequence starts with <code>0, 1</code>.",
        "difficulty": "intermediate",
        "topic": "loops",
        "xp": 25,
        "starter_code": "def fibonacci(n):\n    # Return first n Fibonacci numbers as a list\n    pass\n",
        "test_code": "print(fibonacci(1))\nprint(fibonacci(5))\nprint(fibonacci(8))",
        "expected_output": "[0]\n[0, 1, 1, 2, 3]\n[0, 1, 1, 2, 3, 5, 8, 13]",
        "hints": [
            "Start with <code>[0, 1]</code> and build from there",
            "Each number is the sum of the previous two"
        ]
    },
    {
        "id": 12,
        "title": "Count Vowels",
        "description": "Write a function <code>count_vowels(s)</code> that returns the number of vowels (a, e, i, o, u) in a string. Case-insensitive.",
        "difficulty": "intermediate",
        "topic": "strings",
        "xp": 25,
        "starter_code": "def count_vowels(s):\n    # Count the vowels in the string\n    pass\n",
        "test_code": "print(count_vowels('hello'))\nprint(count_vowels('AEIOU'))\nprint(count_vowels('xyz'))",
        "expected_output": "2\n5\n0",
        "hints": [
            "Define a string of vowels: <code>'aeiou'</code>",
            "Convert input to lowercase first"
        ]
    },
    {
        "id": 13,
        "title": "List Average",
        "description": "Write a function <code>average(lst)</code> that returns the average of a list of numbers. Return <code>0</code> for an empty list.",
        "difficulty": "intermediate",
        "topic": "lists",
        "xp": 25,
        "starter_code": "def average(lst):\n    # Return the average of the list\n    pass\n",
        "test_code": "print(average([1, 2, 3, 4, 5]))\nprint(average([10, 20]))\nprint(average([]))",
        "expected_output": "3.0\n15.0\n0",
        "hints": [
            "Use <code>sum()</code> and <code>len()</code>",
            "Handle the empty list case first to avoid division by zero"
        ]
    },
    {
        "id": 14,
        "title": "Remove Duplicates",
        "description": "Write a function <code>remove_duplicates(lst)</code> that returns a new list with duplicates removed, preserving the original order.",
        "difficulty": "intermediate",
        "topic": "lists",
        "xp": 25,
        "starter_code": "def remove_duplicates(lst):\n    # Remove duplicates while keeping order\n    pass\n",
        "test_code": "print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))\nprint(remove_duplicates([1, 1, 1]))\nprint(remove_duplicates([]))",
        "expected_output": "[1, 2, 3, 4, 5]\n[1]\n[]",
        "hints": [
            "Use a <code>set</code> to track seen elements",
            "Iterate and only add elements you haven't seen before"
        ]
    },

    # ═══════════════════════ ADVANCED (50 XP each) ═══════════════════════
    {
        "id": 15,
        "title": "Prime Number Check",
        "description": "Write a function <code>is_prime(n)</code> that returns <code>True</code> if n is a prime number, <code>False</code> otherwise.",
        "difficulty": "advanced",
        "topic": "logic",
        "xp": 50,
        "starter_code": "def is_prime(n):\n    # Check if n is a prime number\n    pass\n",
        "test_code": "print(is_prime(2))\nprint(is_prime(17))\nprint(is_prime(1))\nprint(is_prime(15))",
        "expected_output": "True\nTrue\nFalse\nFalse",
        "hints": [
            "Numbers less than 2 are not prime",
            "Only check divisors up to the square root of n"
        ]
    },
    {
        "id": 16,
        "title": "Bubble Sort",
        "description": "Write a function <code>bubble_sort(lst)</code> that sorts a list in ascending order using the bubble sort algorithm. Do <strong>NOT</strong> use the built-in <code>sort()</code>.",
        "difficulty": "advanced",
        "topic": "lists",
        "xp": 50,
        "starter_code": "def bubble_sort(lst):\n    # Sort the list using bubble sort\n    pass\n",
        "test_code": "print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))\nprint(bubble_sort([5, 1, 4, 2, 8]))\nprint(bubble_sort([1]))",
        "expected_output": "[11, 12, 22, 25, 34, 64, 90]\n[1, 2, 4, 5, 8]\n[1]",
        "hints": [
            "Compare adjacent elements and swap if out of order",
            "Repeat passes until no swaps are needed"
        ]
    },
    {
        "id": 17,
        "title": "Binary Search",
        "description": "Write a function <code>binary_search(lst, target)</code> that returns the index of <code>target</code> in a sorted list, or <code>-1</code> if not found.",
        "difficulty": "advanced",
        "topic": "logic",
        "xp": 50,
        "starter_code": "def binary_search(lst, target):\n    # Find target in sorted list, return index or -1\n    pass\n",
        "test_code": "print(binary_search([1, 3, 5, 7, 9, 11], 7))\nprint(binary_search([1, 3, 5, 7, 9, 11], 4))\nprint(binary_search([2, 4, 6, 8], 2))",
        "expected_output": "3\n-1\n0",
        "hints": [
            "Use two pointers: <code>low</code> and <code>high</code>",
            "Compare the middle element with the target"
        ]
    },
    {
        "id": 18,
        "title": "Caesar Cipher",
        "description": "Write a function <code>caesar_cipher(text, shift)</code> that encrypts text by shifting each letter by <code>shift</code> positions. Preserve case, ignore non-letters.",
        "difficulty": "advanced",
        "topic": "strings",
        "xp": 50,
        "starter_code": "def caesar_cipher(text, shift):\n    # Encrypt text using Caesar cipher\n    pass\n",
        "test_code": "print(caesar_cipher('Hello, World!', 3))\nprint(caesar_cipher('abc', 1))\nprint(caesar_cipher('xyz', 3))",
        "expected_output": "Khoor, Zruog!\nbcd\nabc",
        "hints": [
            "Use <code>ord()</code> and <code>chr()</code> for character codes",
            "Handle wrapping: after 'z' comes 'a'"
        ]
    },
    {
        "id": 19,
        "title": "Flatten Nested List",
        "description": "Write a function <code>flatten(lst)</code> that flattens a nested list into a single flat list.<br>Example: <code>[[1, 2], [3, [4, 5]]]</code> → <code>[1, 2, 3, 4, 5]</code>",
        "difficulty": "advanced",
        "topic": "lists",
        "xp": 50,
        "starter_code": "def flatten(lst):\n    # Flatten a nested list\n    pass\n",
        "test_code": "print(flatten([1, [2, 3], [4, [5, 6]]]))\nprint(flatten([[1, 2], [3, 4]]))\nprint(flatten([1, 2, 3]))",
        "expected_output": "[1, 2, 3, 4, 5, 6]\n[1, 2, 3, 4]\n[1, 2, 3]",
        "hints": [
            "Use recursion to handle nested lists",
            "Check if each element is a list using <code>isinstance()</code>"
        ]
    },
    {
        "id": 20,
        "title": "Anagram Checker",
        "description": "Write a function <code>is_anagram(s1, s2)</code> that returns <code>True</code> if two strings are anagrams. Ignore spaces and case.",
        "difficulty": "advanced",
        "topic": "strings",
        "xp": 50,
        "starter_code": "def is_anagram(s1, s2):\n    # Check if two strings are anagrams\n    pass\n",
        "test_code": "print(is_anagram('listen', 'silent'))\nprint(is_anagram('hello', 'world'))\nprint(is_anagram('Astronomer', 'Moon starer'))",
        "expected_output": "True\nFalse\nTrue",
        "hints": [
            "Sort the characters of both strings and compare",
            "Remove spaces and convert to lowercase first"
        ]
    },
    {
        "id": 21,
        "title": "Word Frequency",
        "description": "Write a function <code>word_frequency(text)</code> that returns a dictionary with the frequency of each word (lowercase). Words are separated by spaces.",
        "difficulty": "advanced",
        "topic": "strings",
        "xp": 50,
        "starter_code": "def word_frequency(text):\n    # Return a dict of word frequencies\n    pass\n",
        "test_code": "result = word_frequency('the cat sat on the mat')\nfor k in sorted(result.keys()):\n    print(f'{k}: {result[k]}')\nprint('---')\nresult2 = word_frequency('hello hello world')\nfor k in sorted(result2.keys()):\n    print(f'{k}: {result2[k]}')",
        "expected_output": "cat: 1\nmat: 1\non: 1\nsat: 1\nthe: 2\n---\nhello: 2\nworld: 1",
        "hints": [
            "Split the text into words using <code>.split()</code>",
            "Use a dictionary to count occurrences"
        ]
    },
]


# ──────────────────────────────────────────────────────────────────────
# Routes
# ──────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    """Landing page."""
    stats = {
        'total_challenges': len(CHALLENGES),
        'beginner': len([c for c in CHALLENGES if c['difficulty'] == 'beginner']),
        'intermediate': len([c for c in CHALLENGES if c['difficulty'] == 'intermediate']),
        'advanced': len([c for c in CHALLENGES if c['difficulty'] == 'advanced']),
        'topics': len(set(c['topic'] for c in CHALLENGES)),
    }
    return render_template('index.html', stats=stats)


@app.route('/challenges')
def challenges():
    """Challenge browser page."""
    return render_template('challenges.html', challenges=CHALLENGES)


@app.route('/playground/<int:challenge_id>')
def playground(challenge_id):
    """Code playground for a specific challenge."""
    challenge = next((c for c in CHALLENGES if c['id'] == challenge_id), None)
    if not challenge:
        return "Challenge not found", 404

    # Find prev/next challenge ids
    idx = next(i for i, c in enumerate(CHALLENGES) if c['id'] == challenge_id)
    prev_id = CHALLENGES[idx - 1]['id'] if idx > 0 else None
    next_id = CHALLENGES[idx + 1]['id'] if idx < len(CHALLENGES) - 1 else None

    return render_template(
        'playground.html',
        challenge=challenge,
        challenge_json=json.dumps(challenge),
        prev_id=prev_id,
        next_id=next_id,
        total=len(CHALLENGES)
    )


@app.route('/api/challenges')
def api_challenges():
    """Return all challenges as JSON."""
    return jsonify(CHALLENGES)


@app.route('/api/run', methods=['POST'])
def run_code():
    """Execute user's Python code and validate against test cases."""
    data = request.get_json()
    code = data.get('code', '')
    challenge_id = data.get('challenge_id')

    # Find challenge
    challenge = next((c for c in CHALLENGES if c['id'] == challenge_id), None)

    try:
        # Combine user code with test code
        full_code = code
        if challenge and challenge.get('test_code'):
            full_code += "\n\n# --- Test Cases ---\n" + challenge['test_code']

        # Write code to a temporary file
        fd, temp_path = tempfile.mkstemp(suffix='.py', prefix='cq_')
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                f.write(full_code)

            # Execute with timeout and restricted environment
            result = subprocess.run(
                [sys.executable, '-u', temp_path],
                capture_output=True,
                text=True,
                timeout=5,
                cwd=tempfile.gettempdir(),
                env={
                    'PATH': os.environ.get('PATH', ''),
                    'PYTHONPATH': '',
                    'PYTHONDONTWRITEBYTECODE': '1',
                }
            )
        finally:
            try:
                os.unlink(temp_path)
            except OSError:
                pass

        output = result.stdout.rstrip('\n')
        error = result.stderr.strip()

        # Filter out common harmless warnings from error output
        if error:
            # Keep only actual errors, not deprecation warnings etc.
            error_lines = [
                line for line in error.split('\n')
                if not line.startswith('Traceback') or True  # keep tracebacks
            ]
            error = '\n'.join(error_lines)

        if result.returncode != 0 and error:
            return jsonify({
                'success': False,
                'output': output,
                'error': error,
                'passed': False,
                'xp': 0
            })

        # Validate output against expected
        passed = False
        if challenge:
            expected = challenge['expected_output'].strip()
            actual = output.strip()
            passed = actual == expected

        return jsonify({
            'success': True,
            'output': output,
            'error': error if error else '',
            'passed': passed,
            'xp': challenge['xp'] if passed and challenge else 0,
            'expected': challenge['expected_output'] if challenge and not passed else ''
        })

    except subprocess.TimeoutExpired:
        # Clean up temp file on timeout
        try:
            os.unlink(temp_path)
        except (OSError, NameError):
            pass
        return jsonify({
            'success': False,
            'output': '',
            'error': '⏱️ Time Limit Exceeded (5 seconds). Your code took too long — check for infinite loops!',
            'passed': False,
            'xp': 0
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'output': '',
            'error': f'Server error: {str(e)}',
            'passed': False,
            'xp': 0
        })


# ──────────────────────────────────────────────────────────────────────
# Run
# ──────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    print("\n🚀 CodeQuest is running at http://localhost:5000\n")
    app.run(debug=True, port=5000)
