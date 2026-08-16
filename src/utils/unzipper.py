import zipfile
import os


class UnzipRNX:
    def __init__(self, path):
        self.path = path

    def unzip_rinex(self):
        for zipped_file in os.listdir(self.path):
            with zipfile.ZipFile(f'{os.path.join(self.path, zipped_file)}', mode='r') as zf:
                content = zf.namelist()
                for ct in content:
                    filecont = zf.read(ct)
                    # print(filecont.decode('utf-8'))
                    return filecont


if __name__ == "__main__":
    unzip = UnzipRNX()
    re = unzip.unzip_rinex()
    print(re.decode('utf-8'))

