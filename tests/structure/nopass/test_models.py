import base64
import unittest

import nopass.models


class StructureTestSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.MODULE = nopass.models
    
    def test_function_exists_generate_token(self):
        functions = _get_function_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'Z2VuZXJhdGVfdG9rZW4=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'Z2VuZXJhdGVfdG9rZW4=').decode()}` "
                f"is not found, but it was marked as required."
        )
        
    def test_function_signature_match_generate_token(self):
        functions = _get_function_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'Z2VuZXJhdGVfdG9rZW4=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'Z2VuZXJhdGVfdG9rZW4=').decode()}` "
                f"is not found, but it was marked as required."
        )
        args = _get_function_arg_names(
            self.MODULE,
            base64.b64decode(b'Z2VuZXJhdGVfdG9rZW4=').decode()
        )
        self.assertEqual(
            0,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'Z2VuZXJhdGVfdG9rZW4=').decode()}` "
                f"should have exactly 0 argument(s)."
        )
        
    def test_class_exists_authtoken(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'QXV0aFRva2Vu').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'QXV0aFRva2Vu').decode()}` "
                f"is not found, but it was marked as required."
        )
        
    def test_class_exists_tokenmanager(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"is not found, but it was marked as required."
        )
        
    def test_class_function_exists_tokenmanager_active(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()
        )
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_tokenmanager_active(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()
        )
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode()
        )
        self.assertEqual(
            1,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"should have 1 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmFjdGl2ZQ==').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"should be called "
                f"`self`."
        )
        
    def test_class_function_exists_tokenmanager_inactive(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()
        )
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_tokenmanager_inactive(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()
        )
        self.assertIn(
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode()
        )
        self.assertEqual(
            1,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"should have 1 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode(),
            base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2VyLmluYWN0aXZl').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VG9rZW5NYW5hZ2Vy').decode()}` "
                f"should be called "
                f"`self`."
        )
        

# === Internal functions, do not modify ===
import inspect

from types import ModuleType
from typing import List


def _get_function_names(module: ModuleType) -> List[str]:
    names = []
    functions = inspect.getmembers(module, lambda member: inspect.isfunction(member))
    for name, fn in functions:
        if fn.__module__ == module.__name__:
            names.append(name)
    return names


def _get_function_arg_names(module: ModuleType, fn_name: str) -> List[str]:
    arg_names = []
    functions = inspect.getmembers(module, lambda member: inspect.isfunction(member))
    for name, fn in functions:
        if fn.__module__ == module.__name__:
            if fn.__qualname__ == fn_name:
                args_spec = inspect.getfullargspec(fn)
                arg_names = args_spec.args
                if args_spec.varargs is not None:
                    arg_names.extend(args_spec.varargs)
                if args_spec.varkw is not None:
                    arg_names.extend(args_spec.varkw)
                arg_names.extend(args_spec.kwonlyargs)
                break
    return arg_names


def _get_class_names(module: ModuleType) -> List[str]:
    names = []
    classes = inspect.getmembers(module, lambda member: inspect.isclass(member))
    for name, cls in classes:
        if cls.__module__ == module.__name__:
            names.append(name)
    return names


def _get_class_function_names(module: ModuleType, cls_name: str) -> List[str]:
    fn_names = []
    classes = inspect.getmembers(module, lambda member: inspect.isclass(member))
    for cls_name_, cls in classes:
        if cls.__module__ == module.__name__:
            if cls_name_ == cls_name:
                functions = inspect.getmembers(
                    cls,
                    lambda member: inspect.ismethod(member)
                    or inspect.isfunction(member),
                )
                for fn_name, fn in functions:
                    fn_names.append(fn.__qualname__)
                break
    return fn_names


def _get_class_function_arg_names(
    module: ModuleType, cls_name: str, fn_name: str
) -> List[str]:
    arg_names = []
    classes = inspect.getmembers(module, lambda member: inspect.isclass(member))
    for cls_name_, cls in classes:
        if cls.__module__ == module.__name__:
            if cls_name_ == cls_name:
                functions = inspect.getmembers(
                    cls,
                    lambda member: inspect.ismethod(member)
                    or inspect.isfunction(member),
                )
                for fn_name_, fn in functions:
                    if fn.__qualname__ == fn_name:
                        args_spec = inspect.getfullargspec(fn)
                        arg_names = args_spec.args
                        if args_spec.varargs is not None:
                            arg_names.extend(args_spec.varargs)
                        if args_spec.varkw is not None:
                            arg_names.extend(args_spec.varkw)
                        arg_names.extend(args_spec.kwonlyargs)
                        break
                break
    return arg_names
