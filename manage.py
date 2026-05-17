#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'usajobscareers.settings')
    try:
        from django.core.management import execute_from_command_line
        
        # Monkeypatch: Fix Django 5.x compatibility with Python 3.14 (Beta)
        # Python 3.14 changed how copying works, breaking Django templates.
        # This fix manually handles the copy process for these objects.
        import django.template.context
        
        def patched_copy(self):
            obj = type(self).__new__(type(self))
            obj.__dict__ = self.__dict__.copy()
            obj.dicts = self.dicts[:]
            return obj
            
        django.template.context.Context.__copy__ = patched_copy
        django.template.context.RequestContext.__copy__ = patched_copy
        
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()

