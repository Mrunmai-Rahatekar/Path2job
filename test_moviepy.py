import sys
print("Python version:", sys.version)
print("Python path:", sys.path)

try:
    import moviepy
    print("Moviepy version:", moviepy.__version__)
    print("Moviepy location:", moviepy.__file__)
except ImportError as e:
    print("Error importing moviepy:", e) 