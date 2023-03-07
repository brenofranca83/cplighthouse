import sys

from csharp_parser import parse_all_csharp_files

# command line should be like
# python main_experiment_2.py /path/to/project
if __name__ == "__main__":
    parse_all_csharp_files(f"{sys.argv[1]}")
