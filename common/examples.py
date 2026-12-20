"""Small published examples, with part-specific inputs where necessary."""

type Example = tuple[int, int, int, str, int | str]

EXAMPLES: list[Example] = [
    (2015, 1, 1, "(())", 0),
    (2015, 1, 2, "()())", 5),
    (2015, 2, 1, "2x3x4\n1x1x10", 101),
    (2015, 2, 2, "2x3x4\n1x1x10", 48),
    (2015, 3, 1, "^>v<", 4),
    (2015, 3, 2, "^v^v^v^v^v", 11),
    (2015, 5, 1, "ugknbfddgicrmopn\naaa\njchzalrnumimnmhp", 2),
    (2015, 5, 2, "qjhvhtzxzqqjkmpb\nxxyxx\nuurcxstgmygtbstg", 2),
    (2015, 8, 1, r'""' + "\n" + r'"abc"' + "\n" + r'"aaa\"aaa"' + "\n" + r'"\x27"', 12),
    (2015, 12, 1, '[1,{"c":"red","b":2},3]', 6),
    (2015, 12, 2, '[1,{"c":"red","b":2},3]', 4),
    (2015, 25, 1, "row 6, column 6", 27995004),
    (2016, 1, 1, "R2, L3", 5),
    (2016, 1, 2, "R8, R4, R4, R8", 4),
    (2016, 2, 1, "ULL\nRRDDD\nLURDL\nUUUUD", "1985"),
    (2016, 2, 2, "ULL\nRRDDD\nLURDL\nUUUUD", "5DB3"),
    (2016, 9, 1, "X(8x2)(3x3)ABCY", 18),
    (2016, 9, 2, "X(8x2)(3x3)ABCY", 20),
    (2016, 19, 1, "5", 3),
    (2016, 19, 2, "5", 2),
    (2017, 1, 1, "1122", 3),
    (2017, 1, 2, "1212", 6),
    (2017, 3, 1, "1024", 31),
    (2017, 3, 2, "747", 806),
    (2017, 5, 1, "0\n3\n0\n1\n-3", 5),
    (2017, 5, 2, "0\n3\n0\n1\n-3", 10),
    (2017, 6, 1, "0 2 7 0", 5),
    (2017, 6, 2, "0 2 7 0", 4),
    (2017, 9, 1, "{{{}}}", 6),
    (2017, 9, 2, "<random characters>", 17),
    (2017, 11, 1, "ne,ne,sw,sw", 0),
    (2017, 11, 2, "ne,ne,sw,sw", 2),
    (2018, 1, 1, "+1\n-2\n+3\n+1", 3),
    (2018, 1, 2, "+1\n-2\n+3\n+1", 2),
    (2018, 5, 1, "dabAcCaCBAcCcaDA", 10),
    (2018, 5, 2, "dabAcCaCBAcCcaDA", 4),
    (2018, 8, 1, "2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2", 138),
    (2018, 8, 2, "2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2", 66),
    (2018, 14, 1, "9", "5158916779"),
    (2018, 14, 2, "51589", 9),
    (2019, 1, 1, "12\n14\n1969\n100756", 34241),
    (2019, 1, 2, "12\n14\n1969\n100756", 51316),
    (2019, 3, 1, "R8,U5,L5,D3\nU7,R6,D4,L4", 6),
    (2019, 3, 2, "R8,U5,L5,D3\nU7,R6,D4,L4", 30),
    (2019, 16, 1, "80871224585914546619083218645595", "24176176"),
    (2019, 16, 2, "03036732577212944063491565474664", "84462026"),
    (2019, 18, 1, "#########\n#b.A.@.a#\n#########", 8),
    (2019, 18, 2, "#######\n#a.#Cd#\n##...##\n##.@.##\n##...##\n#cB#Ab#\n#######", 8),
    (2020, 1, 1, "1721\n979\n366\n299\n675\n1456", 514579),
    (2020, 1, 2, "1721\n979\n366\n299\n675\n1456", 241861950),
    (2020, 2, 1, "1-3 a: abcde\n1-3 b: cdefg\n2-9 c: ccccccccc", 2),
    (2020, 2, 2, "1-3 a: abcde\n1-3 b: cdefg\n2-9 c: ccccccccc", 1),
    (
        2020,
        3,
        1,
        "..##.......\n#...#...#..\n.#....#..#.\n..#.#...#.#\n.#...##..#.\n"
        "..#.##.....\n.#.#.#....#\n.#........#\n#.##...#...\n#...##....#\n.#..#...#.#",
        7,
    ),
    (
        2020,
        3,
        2,
        "..##.......\n#...#...#..\n.#....#..#.\n..#.#...#.#\n.#...##..#.\n"
        "..#.##.....\n.#.#.#....#\n.#........#\n#.##...#...\n#...##....#\n.#..#...#.#",
        336,
    ),
    (
        2020,
        4,
        1,
        "ecl:gry pid:860033327 eyr:2020 hcl:#fffffd\n"
        "byr:1937 iyr:2017 cid:147 hgt:183cm\n\n"
        "iyr:2013 ecl:amb cid:350 eyr:2023 pid:028048884\n"
        "hcl:#cfa07d byr:1929\n\n"
        "hcl:#ae17e1 iyr:2013\neyr:2024\n"
        "ecl:brn pid:760753108 byr:1931\nhgt:179cm\n\n"
        "hcl:#cfa07d eyr:2025 pid:166559648\n"
        "iyr:2011 ecl:brn hgt:59in",
        2,
    ),
    (
        2020,
        4,
        2,
        "eyr:1972 cid:100\nhcl:#18171d ecl:amb hgt:170 pid:186cm iyr:2018 byr:1926\n\n"
        "iyr:2019\nhcl:#602927 eyr:1967 hgt:170cm\necl:grn pid:012533040 byr:1946\n\n"
        "hcl:dab227 iyr:2012\n"
        "ecl:brn hgt:182cm pid:021572410 eyr:2020 byr:1992 cid:277\n\n"
        "hgt:59cm ecl:zzz\neyr:2038 hcl:74454a iyr:2023\npid:3556412378 byr:2007\n\n"
        "pid:087499704 hgt:74in ecl:grn iyr:2012 eyr:2030 byr:1980\nhcl:#623a2f\n\n"
        "eyr:2029 ecl:blu cid:129 byr:1989\n"
        "iyr:2014 pid:896056539 hcl:#a97842 hgt:165cm\n\n"
        "hcl:#888785\nhgt:164cm byr:2001 iyr:2015 cid:88\n"
        "pid:545766238 ecl:hzl\neyr:2022\n\n"
        "iyr:2010 hgt:158cm hcl:#b6652a ecl:blu byr:1944 eyr:2021 pid:093154719",
        4,
    ),
    (2020, 5, 1, "FBFBBFFRLR\nBFFFBBFRRR\nFFFBBBFRRR\nBBFFBBFRLL", 820),
    (2020, 6, 1, "abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb", 11),
    (2020, 6, 2, "abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb", 6),
]

EXAMPLES += [
    (
        2015,
        9,
        1,
        "London to Dublin = 464\nLondon to Belfast = 518\nDublin to Belfast = 141",
        605,
    ),
    (
        2015,
        9,
        2,
        "London to Dublin = 464\nLondon to Belfast = 518\nDublin to Belfast = 141",
        982,
    ),
    (2015, 19, 1, "H => HO\nH => OH\nO => HH\n\nHOH", 4),
    (
        2016,
        4,
        1,
        "aaaaa-bbb-z-y-x-123[abxyz]\na-b-c-d-e-f-g-h-987[abcde]\nnot-a-real-room-404[oarel]\ntotally-real-room-200[decoy]",
        1514,
    ),
    (2017, 10, 2, "", "a2582a3a0e66e6e86e3812dcb672a272"),
    (2017, 13, 1, "0: 3\n1: 2\n4: 4\n6: 4", 24),
    (2017, 13, 2, "0: 3\n1: 2\n4: 4\n6: 4", 10),
    (
        2017,
        19,
        1,
        "     |          \n     |  +--+    \n     A  |  C    \n"
        " F---|----E|--+ \n     |  |  |  D \n     +B-+  +--+ ",
        "ABCDEF",
    ),
    (
        2017,
        19,
        2,
        "     |          \n     |  +--+    \n     A  |  C    \n"
        " F---|----E|--+ \n     |  |  |  D \n     +B-+  +--+ ",
        38,
    ),
    (2018, 2, 1, "abcdef\nbababc\nabbcde\nabcccd\naabcdd\nabcdee\nababab", 12),
    (2018, 2, 2, "abcde\nfghij\nklmno\npqrst\nfguij\naxcye\nwvxyz", "fgij"),
    (2018, 3, 1, "#1 @ 1,3: 4x4\n#2 @ 3,1: 4x4\n#3 @ 5,5: 2x2", 4),
    (2018, 3, 2, "#1 @ 1,3: 4x4\n#2 @ 3,1: 4x4\n#3 @ 5,5: 2x2", 3),
    (2018, 9, 1, "9 players; last marble is worth 25 points", 32),
    (2018, 20, 1, "^ENWWW(NEEE|SSE(EE|N))$", 10),
    (2019, 10, 1, ".#..#\n.....\n#####\n....#\n...##", 8),
    (
        2019,
        14,
        1,
        "10 ORE => 10 A\n1 ORE => 1 B\n7 A, 1 B => 1 C\n7 A, 1 C => 1 D\n"
        "7 A, 1 D => 1 E\n7 A, 1 E => 1 FUEL",
        31,
    ),
    (2019, 16, 1, "19617804207202209144916044189917", "73745418"),
    (2019, 16, 1, "69317163492948606335995924319873", "52432133"),
    (2019, 24, 1, "....#\n#..#.\n#..##\n..#..\n#....", 2129920),
]
