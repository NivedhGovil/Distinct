import argparse
import json


def main():
    count = {}
    parser = argparse.ArgumentParser(description = "Finding distinct command-line arguments")
    parser.add_argument("-i","--ignore-case", action = "store_true", help = "if ignoring case")
    parser.add_argument("words", nargs="+", type = str, help = "words")
    parser.add_argument("--json",  action="store_true", help="output results as JSON")
    parser.add_argument("-r", "--reverse", action = "store_true", help = "descending sort by counts of words")
    parser.add_argument("--a", action = "store_true", help = "shows the no. of distinct words.")
    args = parser.parse_args()
    counts(args, count)
    json_reverse_check(args, count)
    args_show(args,count)

def counts(args, count):
  for word in args.words:
    if args.ignore_case:
      key = word.lower()
      count[key] = count.get(key, 0) + 1 # It gets the current count of key in count (defaulting to 0 if missing), adds 1, and saves it back under key.
    else:
      count[word] = count.get(word, 0) + 1
def json_reverse_check(args, count):
    if args.json: 
        ranked = sorted(count.items(), key=lambda item: item[1])
        if not args.reverse:
            print(json.dumps(dict(ranked), indent=2))
        else: 
            ranked = sorted(count.items(), key=lambda item: item[1], reverse = True)
            print(json.dumps(dict(ranked), indent=2))
    elif not args.json: 
        if not args.reverse: 
            for index, (key, value) in enumerate(sorted(count.items(), key=lambda item: item[1])):
                print(f"{value} {key}")
        else: 
            for index, (key, value) in enumerate(sorted(count.items(), key=lambda item: item[1], reverse=True)):
                print(f"{value} {key}")
    

def args_show(args, count): 
    if args.a: 
        print(len(count))


if __name__ == "__main__":
    main()
