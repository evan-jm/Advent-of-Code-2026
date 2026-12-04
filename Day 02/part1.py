def get_content_from_program():
    with open('program.txt', 'r') as f:
        content = f.read()
    f.close()
    return content.strip()

def get_pos_in_cur_chunk(cur_letter):
    match cur_letter:
        case "r": return 1
        case "o": return 2
        case "y": return 3
        case "g": return 4
        case "b": return 5
        case "v": return 6
        case _: return 0

def get_letter_in_cur_chunk(cur_pos):
    match cur_pos:
        case 1: return "r"
        case 2: return "o"
        case 3: return "y"
        case 4: return "g"
        case 5: return "b"
        case 6: return "v"
        case _: return 0

def traverse_to_target(cur_pos, tar_letter):
    chunk_tar_pos = get_pos_in_cur_chunk(tar_letter)    # get index of letter in local chunk ("y" => 3)
    chunk_cur_pos = cur_pos % 6                         # get index of current position in local (47 => 47/6 = 7 + 5/6 => 5)
    if chunk_cur_pos == 0: chunk_cur_pos = 6            # if it's 0 (on a v) make it matching 6
    new_pos = 0
    if chunk_tar_pos > chunk_cur_pos:
        new_pos = cur_pos + (chunk_tar_pos - chunk_cur_pos)
    elif chunk_tar_pos < chunk_cur_pos:
        space_between = chunk_cur_pos - chunk_tar_pos
        move = 6 - space_between
        new_pos = cur_pos + move
    else:
        new_pos = cur_pos + 6
    print(get_letter_in_cur_chunk(chunk_cur_pos), tar_letter, chunk_tar_pos, chunk_cur_pos, new_pos - cur_pos)
    return new_pos

def main():
    cur_pos = 1
    program = get_content_from_program()
    for char in program:
        cur_pos = traverse_to_target(cur_pos, char)
    return cur_pos - 1


if __name__ == "__main__":
    print(main())