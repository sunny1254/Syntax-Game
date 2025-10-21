from flask import Flask, render_template, request, jsonify
import random


app = Flask(__name__)

SYNTAX_SNIPPETS = [
  {
    "buggy": "print 'Hello World!'",
    "hint": "ลืมวงเล็บในฟังก์ชัน print",
    "answer": "print('Hello World!')"
  },
  {
    "buggy": "name = input('Enter name')\nprint('Hello' name)",
    "hint": "การต่อ string ต้องใช้เครื่องหมาย +",
    "answer": "name = input('Enter name')\nprint('Hello ' + name)"
  },
  {
    "buggy": "age = 17\nprint('My age is ' + age)",
    "hint": "แปลงตัวเลขเป็น string ก่อนต่อข้อความ",
    "answer": "age = 17\nprint('My age is ' + str(age))"
  },
  {
    "buggy": "x, y = 10\nprint(x + y)",
    "hint": "ต้องใส่ค่าทั้งสองฝั่งของการกำหนดตัวแปรคู่",
    "answer": "x, y = 10, 20\nprint(x + y)"
  },
  {
    "buggy": "score = 70\nif score > 50\n    print('Pass')",
    "hint": "ลืมเครื่องหมายโคลอน ':' หลัง if",
    "answer": "score = 70\nif score > 50:\n    print('Pass')"
  },
  {
    "buggy": "if True:\nprint('Yes')",
    "hint": "บรรทัดใน if ต้องเยื้อง (indent)",
    "answer": "if True:\n    print('Yes')"
  },
  {
    "buggy": "if x = 10:\n    print('Ten')",
    "hint": "การเปรียบเทียบต้องใช้ == ไม่ใช่ =",
    "answer": "if x == 10:\n    print('Ten')"
  },
  {
    "buggy": "for i in range(1, 5)\n    print(i)",
    "hint": "ลืมใส่ ':' หลัง for",
    "answer": "for i in range(1, 5):\n    print(i)"
  },
  {
    "buggy": "i = 0\nwhile i < 5:\n    print(i)",
    "hint": "ลืมเพิ่มค่า i ทำให้ loop ไม่จบ",
    "answer": "i = 0\nwhile i < 5:\n    print(i)\n    i += 1"
  },
  {
    "buggy": "sum = 0\nfor i in range(1, 10):\n    sum = sum + i\nprint(sum)",
    "hint": "range(1, 10) จะหยุดที่ 9 ถ้าอยากรวมถึง 10 ต้องใช้ 11",
    "answer": "sum = 0\nfor i in range(1, 11):\n    sum = sum + i\nprint(sum)"
  },
  {
    "buggy": "def say_hello\n    print('Hello!')",
    "hint": "ลืมวงเล็บหลังชื่อฟังก์ชัน และลืมใส่ ':'",
    "answer": "def say_hello():\n    print('Hello!')"
  },
  {
    "buggy": "def add(a, b):\n    print(a + b)\nresult = add(5, 3)\nprint(result)",
    "hint": "ลืมใช้ return แทน print ภายในฟังก์ชัน",
    "answer": "def add(a, b):\n    return a + b\nresult = add(5, 3)\nprint(result)"
  },
  {
    "buggy": "def show():\n    print(msg)\nshow()\nmsg = 'Hi!'",
    "hint": "ตัวแปร msg ถูกใช้ก่อนประกาศ",
    "answer": "msg = 'Hi!'\ndef show():\n    print(msg)\nshow()"
  },
  {
    "buggy": "nums = [1, 2, 3, 4, 5]\nprint(nums[5])",
    "hint": "index เกินขนาด list",
    "answer": "nums = [1, 2, 3, 4, 5]\nprint(nums[4])"
  },
  {
    "buggy": "numbers = [1, 2, 3]\nnumbers.remove(0)",
    "hint": "ค่า 0 ไม่มีใน list",
    "answer": "numbers = [1, 2, 3]\nnumbers.remove(1)"
  },
  {
    "buggy": "fruits = {'a':'apple', 'b':'banana'}\nprint(fruits[a])",
    "hint": "key ต้องเป็น string",
    "answer": "fruits = {'a':'apple', 'b':'banana'}\nprint(fruits['a'])"
  },
  {
    "buggy": "print(10 / 0)",
    "hint": "หารด้วยศูนย์ไม่ได้ ควรใช้ try-except",
    "answer": "try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')"
  },
  {
    "buggy": "x = '5'\nprint(x + 1)",
    "hint": "แปลง string เป็น int ก่อนบวก",
    "answer": "x = '5'\nprint(int(x) + 1)"
  },
  {
    "buggy": "n = input('Enter number: ')\nif n % 2 == 0:\n    print('Even')\nelse:\n    print('Odd')",
    "hint": "input() คืนค่าเป็น string ต้องแปลงเป็น int ก่อน",
    "answer": "n = int(input('Enter number: '))\nif n % 2 == 0:\n    print('Even')\nelse:\n    print('Odd')"
  },
  {
    "buggy": "def greet(name):\n    return 'Hi' + name\n\nprint(greet())",
    "hint": "ฟังก์ชันนี้ต้องรับอาร์กิวเมนต์ 1 ตัว",
    "answer": "def greet(name):\n    return 'Hi' + name\n\nprint(greet('John'))"
  }
]

@app.route('/')
def index():
    return render_template('syntax_game.html')

@app.route('/get_question', methods=['GET'])
def get_question():
    question = random.choice(SYNTAX_SNIPPETS)
    return jsonify(question)

@app.route('/check_answer', methods=['POST'])
def check_answer():
    data = request.get_json()
    user_code = data['user_code'].strip()
    correct_answer = data['answer'].strip()

    if user_code == correct_answer:
        return jsonify({"ok": True, "msg": "ถูกต้อง ✅"})
    else:
        return jsonify({"ok": False, "msg": "ยังไม่ถูก ลองใหม่"})
    
if __name__ == "__main__":
    app.run(debug=True)
