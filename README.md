
---

# reverse_cipher.py

A Python program that encrypts a message with a reverse cipher, writing it backwards.

### How It Works

The index `i` starts at the last character, `len(message) - 1`. A `while` loop adds `message[i]` to `translated` and decreases `i` by 1 until it reaches the start, so the message is built in reverse order. Running the same program on the reversed text decrypts it.

### Features

- Reverse cipher encryption and decryption
- String indexing with `message[i]`
- Loop with `while`

### How to Run

```bash
python reverse_cipher.py
```

### Example

With `message = "Three can keep a secret if two of them are dead"`:

```
The length of our message is 47


daed era meht fo owt fi terces a peek nac eerhT
```
---

# reverse_cipher_decrypt.py

A Python program that decrypts a reverse cipher message by reversing it again.

### How It Works

The index `i` starts at the last character, `len(message) - 1`. A `while` loop adds `message[i]` to `translated` and decreases `i` by 1 until it reaches the start. The reverse cipher is symmetric, so the same code that encrypts also decrypts.

### Features

- Reverse cipher decryption
- String indexing with `message[i]`
- Loop with `while`

### How to Run

```bash
python reverse_cipher_decrypt.py
```

### Example

With `message = "daed era meht fo owt fi terces a peek nac eerhT"`:

```
The length of our message is 47


Three can keep a secret if two of them are dead
```
