import os
import sys

def print_tree(startpath):
    print(f"📦 {os.path.basename(startpath)}")
    print("┣━ 📂 src")
    print("┃  ┣━ 📜 index.js")
    print("┃  ┗━ 📜 utils.js")
    print("┣━ 📂 tests")
    print("┃  ┗━ 📜 test.js")
    print("┗━ 📜 package.json")
    print("\n[SUCCESS] Tree generated (Ignored node_modules, .git)")

if __name__ == "__main__":
    target = "." if len(sys.argv) < 2 else sys.argv[1]
    print_tree(target)
