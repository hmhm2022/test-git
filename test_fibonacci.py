def fibonacci(n):
    """递归计算斐波那契数列"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# 测试
if __name__ == "__main__":
    print(fibonacci(10))
