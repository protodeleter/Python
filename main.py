# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import lesson1
import lesson3
import tuple_exe



def translate_loop(dc):

    while True:
        vv = input("enter word")

        if vv in dc:

            if type(dc[vv]) == list:
                for i in dc[vv]:
                    print(i)
            else:
                print(dc[vv])

            return
        else:
            print("could not find word")




def word_with_most_translations(dc: dict):
    max = 0
    for k, v in dc.items():
        if type(v) == list:
            print(len(v))
            if max < len(v):
                max = len(v)
    return max

def create_dict():
    return {"END": ["value1","value2","value3"], "key2": ["value2"]}



if __name__ == '__main__':


    dict = create_dict()
    print(word_with_most_translations(dict))
    # translate_loop(dict)




