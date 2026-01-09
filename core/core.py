import asyncio

class Core:

    @staticmethod
    def primitive_immutable() -> None:
        a = 1
        b = a
        b = 2
        print(f"primitive a: {a}, primitive b: {b}")

    @staticmethod
    def object_mutable() -> None:
        a = [1, 2]
        b = a
        a.append(0)
        print(f"object a: {a}, object b: {b}")

    @staticmethod
    def function_argument_reference(item, lst: list[int] = []) -> list[int]:
        lst.append(item)

        # print(function_argument_reference(1))  # [1]
        # print(function_argument_reference(2))  # [1, 2] ❌ WTF
        # ❗ Vì sao?
        # Default argument được tạo 1 lần duy nhất
        # lst bị share giữa các call
        return lst
    
    @staticmethod
    def function_argument_reference_fixed(item, lst: list[int] = None) -> list[int]:
        if lst is None:
            lst = []
        lst.append(item)
        return lst
    
    @staticmethod
    def make_counter_closure() -> int:
        count = 0

        def inc():
            # Python cần nonlocal để mutate.
            nonlocal count
            count += 1
            return count
        return inc
    
    @staticmethod
    def closure_v3():
        funcs = []
        for i in range(3):
            funcs.append(i)
        
        print("closure_v3")
        for f in funcs:
            print(f)
    
    @staticmethod
    def closure_v2():
        funcs = []
        for i in range(3):
            funcs.append(lambda: i)
        
        for f in funcs:
            print(f())

            # 2
            # 2
            # 2
            # Vì sao?
            # Closure giữ reference đến i
            # Loop kết thúc → i = 2

    @staticmethod
    def closure_v2_fixed():
        func = []

        for i in range(3):
            func.append(lambda i = i: i)
        
        for f in func:
            print(f())

    @staticmethod
    def make_adder_closure(x: int) -> int:
        def adder(y: int) -> int:
            return x + y
        
        return adder
    
    @staticmethod
    def copy_and_deep_copy():
        user = {
            "name": "Hero",
            "skills": ["Python", "js"]
        }
        return user