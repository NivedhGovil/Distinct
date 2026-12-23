import argparse


def main():
    count = {}
    parser = argparse.ArgumentParser(description = "Finding distinct command-line arguments")
    parser.add_argument("-i", action = "store_true", help = "if ignoring case")
    parser.add_argument("words", nargs="+", type = str, help = "words")
    parser.add_argument("-r", "--reverse", action = "store_true", help = "sort Z -> A")
    args = parser.parse_args()

    for i in args.words:
        if args.i == True: 
            i = str(i).lower()
            count[i] = count.get(i,0) + 1
        else:
            count[i] = count.get(i,0) + 1


    if not args.reverse: 
        for index, (key, value) in enumerate(sorted(count.items(), key=lambda item: item[1])):
            print(f"{value} {key}")
    elif args.reverse: 
        for index, (key, value) in enumerate(sorted(count.items(), key=lambda item: item[1], reverse=True)):
                    print(f"{value} {key}")
        
    

if __name__ == "__main__":
    main()
