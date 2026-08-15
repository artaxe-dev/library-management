"""Setup configuration for building and installing the mylibrary package."""
from setuptools import setup, find_packages
setup(
name="mylibrary",               # نام پکیج
version="1.0.0",                # نسخه پکیج
author="Artaxe",             # نام نویسنده
description="A simple library management system",  # توضیح کوتاه
packages=find_packages(),       # جست‌وجو و شناسایی خودکار پوشه‌های پکیج
)
