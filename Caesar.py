import random
class Caesar:
    def __init__(self, key = None):
        if key is None:
            key = random.randint(0, 25)
        if not isinstance(key, (int)) or key > 25 or key < 0:
            raise ValueError
        self.key = key
        
    def get_key(self):
        print ("The key is: " + str(self.key))

    def encrypt(self, text):
        alphabet = ["a", "b", "c", "d", "e", "f", "g", "h",
                "i", 'j', "k", "l", "m", "n", "o", "p", "q",
                "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        new_text = ""
        for letter in text:
            if letter.isalpha():
                if letter in alphabet:
                    place = alphabet.index(letter)
                    new_place = place + self.key
                    if new_place > 25:
                        new_place -= 26
                    new_text += alphabet[new_place]
                else:
                    place = alphabet.index(letter.lower())
                    new_place = place + self.key
                    if new_place > 25:
                        new_place -= 26
                    new_text += alphabet[new_place].upper()
            else:
                new_text += letter
        return new_text

    def decrypt(self, text):
        alphabet = ["a", "b", "c", "d", "e", "f", "g", "h",
                        "i", 'j', "k", "l", "m", "n", "o", "p", "q",
                        "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        new_text = ""
        for letter in text:
            if letter.isalpha():
                if letter in alphabet:
                    place = alphabet.index(letter)
                    new_place = place - self.key
                    if new_place < 0:
                        new_place += 26
                    new_text += alphabet[new_place]
                else:
                    place = alphabet.index(letter.lower())
                    new_place = place - self.key
                    if new_place < 0:
                        new_place += 26
                    new_text += alphabet[new_place].upper()
            else:
                new_text += letter
        return new_text

def main():
    try:
        Caesar(3).encrypt("abc") == "def"
        Caesar(3).encrypt("xyz") == "abc"
        Caesar(3).encrypt("Hello, World!") == "Khoor, Zruog!"
        Caesar(0).encrypt("same") == "same"
        Caesar(3).decrypt("Khoor, Zruog!") == "Hello, World!"
        Caesar(1).decrypt("abc") == "zab"
        Caesar(13).encrypt("Room 101") == "Ebbz 101"
        Caesar("x").encrypt("das")
    except ValueError:
        print( ("Value error- needs to be a number between 0-25"))
        return
    except RecursionError:
        print("Recursion Error")
        return
    except Exception:
        print("There is a bug")
        return
    
if __name__ == "__main__": 
    main()