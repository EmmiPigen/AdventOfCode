// use std::path::{self, Path};
use std::{fs, println};

pub fn read_file(path: &str) -> String {
    fs::read_to_string(path).expect("Failed to read file")
}

pub fn parse_lines(input: &str) -> Vec<String> {
    input.lines().map(String::from).collect()
}

pub fn print_lines(lines: &[&str]) {
    for line in lines {
        println!("{}", line);
    }
}

pub fn process_file(path: &str) -> Vec<String> {
  read_file(path).lines().map(String::from).collect()
}

pub fn quicksort<T: Ord>(mut arr: Vec<T>) -> Vec<T> {
    if arr.len() <= 1 {
        return arr;
    }

    let pivot = arr.remove(0);
    let mut left = vec![];
    let mut right = vec![];

    for item in arr {
        if item <= pivot {
            left.push(item);
        } else {
            right.push(item)
        }
    }

    let mut sorted_left = quicksort(left);
    let mut sorted_right = quicksort(right);

    sorted_left.push(pivot);
    sorted_left.append(&mut sorted_right);

    return sorted_left;
}
