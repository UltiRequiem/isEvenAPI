# isEvenAPI

The premier Python package for checking the even-ness of a number via an API.
Built-ins are overrated, microservices are always best, regardless of scope. I
read it in a medium article, so...

> I did this when I was learning Python 😆

## Main features

- Cache Memorization ➿
- API Retry Handler ♻

## Install

From PyPI 🐍

```sh
pip install isEvenAPI
```

Or from GitHub 🐱

```sh
pip install git+https://github.com/UltiRequiem/isEvenAPI
```

## Usage

As simple as possible 🤗

```python
from is_even import is_even, is_odd, advertisement

print(is_even(10))  # True
print(is_odd(10))  # False

print(advertisement())  # An Advertisement
```

Check the [`examples/`](https://github.com/UltiRequiem/isEvenAPI/blob/main/examples) directory for more information.

## Alternatives

A simpler approach 👇

```python
def is_even(number):
    return number % 2 == 0
```

## CLI Tool

The installation process is the same as before.

The normal way 🧐

```sh
is_even 6 2
True
True
```

Or with the verbose mode 🍹

```sh
is_even 6 2 --verbose
6 is even.
2 is even.
```

## Support

Open an Issue, I will check it as soon as possible 👀

If you want to hurry me up a bit
[send me a tweet](https://x.com/intent/tweet?text=%40UltiRequiem%20) 😆

Don't forget to star the repo ⭐

## Authors

[Eliaz Bobadilla (a.k.a UltiRequiem)](https://github.com/UltiRequiem) - Creator and
Maintainer 💪

See also the full list of
[contributors](https://github.com/UltiRequiem/isEvenAPI/contributors) who
participated in this project.

## Versioning

We use [SemVer](http://semver.org) for versioning. For the versions available,
see the [tags](https://github.com/UltiRequiem/isEvenAPI/tags).

## Licence

Licensed under the MIT License.
