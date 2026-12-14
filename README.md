# epitech-math

My four maths projects from the 1st year at Epitech, written in **Python** (October-December 2026).
Each one is a command-line program with a `-h` option.

| Project | Topic | What it does |
|---|---|---|
| [101pong](101pong) | 3D vectors | From two positions of a ball, finds its speed vector, where it will be later, and the angle at which it hits the paddle |
| [102architect](102architect) | 2D transformations | Moves a point with translations, scalings, rotations and reflections, using 3 × 3 matrices |
| [103cipher](103cipher) | Matrices, cryptography | Encrypts and decrypts a message with the Hill cipher (a key turned into a matrix, then its inverse) |
| [104neutrinos](104neutrinos) | Statistics | Reads values one by one and updates the mean, the standard deviation, the root mean square and the harmonic mean |

## Examples

```
$ ./101pong/101pong 0 0 5 1 1 3 2
The velocity vector of the ball is:
(1.00, 1.00, -2.00)
At time t + 2, ball coordinates will be:
(3.00, 3.00, -1.00)
The incidence angle is:
54.74 degrees
```

```
$ ./102architect/102architect 1 2 -t 2 3 -z 1.5 2
Translation along vector (2, 3)
...
(1.00, 2.00) => (4.50, 10.00)
```

```
$ ./103cipher/103cipher "Hello world" "Key" 0
...
Encrypted message:
17621 7272 21168 10908 12197 11211 22356 12019 21618 11514 7500 10100

$ ./103cipher/103cipher "17621 7272 21168 10908 12197 11211 22356 12019 21618 11514 7500 10100" "Key" 1
...
Decrypted message:
Hello world
```

## What I learned

- Vectors in 3D: speed, position over time, the angle between a vector and a plane (`asin`).
- **Homogeneous coordinates**: putting a translation in a matrix, so that several transformations become one matrix product.
- Matrix product, transpose, **determinant** and **inverse** (2 × 2 and 3 × 3), and why a key with a determinant of 0 cannot be decrypted.
- Rounding problems with floats (`-0.00` instead of `0.00`, `0.9999` instead of `1`).
- Updating statistics after each new value, without keeping every value.
- Writing small Python programs that check their arguments and print errors on the error output.
