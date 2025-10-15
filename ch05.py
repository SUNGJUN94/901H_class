def my_hello(cnt): #cnt 번 반복
    print(__name__)
    for i in range(cnt):
        print("Hello, Python" , end='\t')
        print('Hello, World')


if __name__ == '__main__':
    my_hello(3)