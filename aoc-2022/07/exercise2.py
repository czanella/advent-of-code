class FileTree:
  def __init__(self, files = None, directories = None, parent = None):
    self.files = [] if files is None else []
    self.directories = {} if directories is None else {}
    self.parent = parent

  def directory_sizes(self, collector = None):
    file_sizes = sum(size for (_, size) in self.files)
    directory_sizes = 0
    for sub_directory in self.directories.values():
      directory_sizes += sub_directory.directory_sizes(collector)

    total_size = file_sizes + directory_sizes

    if collector is not None:
      collector.append(total_size)

    return total_size

def read_line(input):
  line = input.readline().strip()
  return line

def parse_files(input):
  root = FileTree()
  root.directories['/'] = FileTree(parent = root)
  current_directory = root

  line = read_line(input)
  while line:
    (_, command, *parameters) = line.strip().split(' ')
    match command:
      case 'cd':
        next_dir = parameters[0]
        if next_dir == '..':
          current_directory = current_directory.parent
        else:
          current_directory = current_directory.directories[parameters[0]]
        line = read_line(input)

      case 'ls':
        line = read_line(input)
        while line and line[0] != '$':
          content, name = line.strip().split(' ')
          if content == 'dir':
            current_directory.directories[name] = FileTree(parent = current_directory)
          else:
            current_directory.files.append((name, int(content)))
          line = read_line(input)

      case '_':
        line = read_line(input)

  return root

tree = parse_files(open(0))
dir_sizes = []
total_size = tree.directory_sizes(dir_sizes)
target_deletion = total_size - 40000000

print(min(size for size in dir_sizes if size >= target_deletion))