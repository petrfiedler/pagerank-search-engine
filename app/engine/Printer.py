class Printer:
    def __init__(self, verbose=False):
        self.verbose = verbose

    def set_verbose(self, verbose):
        self.verbose = verbose

    def print(self, message):
        if self.verbose:
            print('>', message)