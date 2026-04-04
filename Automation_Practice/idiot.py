import pyinputplus as pyin
# import time

while True:
    prompt = "Want to know how to keep an idiot busy for hours?\n"
    response = pyin.inputYesNo(prompt)
    # time.sleep(5)

    if response == 'no': 
        print("Thank you. Have a nice day.")
        break
