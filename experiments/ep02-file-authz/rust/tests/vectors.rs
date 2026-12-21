//! EP02 shared tests, Rust side: the same vectors as python/test_authz.py.
//! Run: cargo test (from the rust folder). SPDX-License-Identifier: Apache-2.0
use std::{fs, path::PathBuf};

fn vectors() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../vectors")
}

fn read(path: PathBuf) -> String {
    fs::read_to_string(path).expect("read vector file")
}

#[test]
fn policy_loads() {
    let rules = ep02_authz::load_policy(&read(vectors().join("policy.tsv"))).unwrap();
    assert_eq!(rules.len(), 9);
}

#[test]
fn cases() {
    let rules = ep02_authz::load_policy(&read(vectors().join("policy.tsv"))).unwrap();
    let cases = ep02_authz::read_cases(&read(vectors().join("cases.tsv")));
    assert_eq!(cases.len(), 32);
    let mut failures = Vec::new();
    for case in &cases {
        let got = ep02_authz::decide(&rules, &case[1], &case[2], &case[3]);
        if got != (case[4].clone(), case[5].clone()) {
            failures.push(format!(
                "{}: expected {} {}, got {} {}",
                case[0], case[4], case[5], got.0, got.1
            ));
        }
    }
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

#[test]
fn bad_policies_are_refused() {
    let mut files: Vec<PathBuf> = fs::read_dir(vectors().join("bad-policies"))
        .unwrap()
        .map(|entry| entry.unwrap().path())
        .filter(|path| path.extension().is_some_and(|ext| ext == "tsv"))
        .collect();
    files.sort();
    assert_eq!(files.len(), 6);
    for path in files {
        let name = path.display().to_string();
        assert!(
            ep02_authz::load_policy(&read(path)).is_err(),
            "{name} should be refused"
        );
    }
}
