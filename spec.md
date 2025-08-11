#
`mr...owp` - queue reg r*
`mr...ow` - math(operator *) reg 1 and 2 into 3
`mr...p` - value r*-1
`pr...` - put register r*
`mi...a...u` - clone reg i* into a*
`meow` - print queue
`mra...o...w...p` -
`:3c-#` - jump conditionally # blocks back if reg 3 is set
`:3-#` - jump # blocks back
`:3c+#` - jump conditionally # blocks back if reg 3 is set
`:3+#` - jump # blocks

| byte | opcode    | blocks |
| ---- | --------- | ------ |
| `0xF#` | `mr...owp`| 1
| `0xC#` | `mr...ow` | 1
| N/A  | `mr...p`  | 1
| `0xD#` | `pr...`   | 1
| `0xA2` | `mi...a...u` | 2
| `0xA1` | `meow`    | 1
| `0xAC` | `:3c-#`   | 2
| `0xAF` | `:3-#`    | 2
| `0xAD` | `:3c+#`   | 2
| `0xAE` | `:3+#`    | 2

## operator
| r | operator |
| - | -------- |
| 1 | +
| 2 | -
| 3 | *
| 4 | /
| 5 | %

## Legend
|   |     |
| - | --- |
| # | a number
| ? | a letter
| ... | prev letter repeats
| ?* | number of letter