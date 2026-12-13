import os

def get_line():
    # One bank detail only: Qiuqiu is a real 3.5 kg Bichon sister.
    return "I was held hostage by a 3.5 kg Bichon named Qiuqiu; negotiators said don't rush her."

def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_line())

if __name__ == '__main__':
    main()
