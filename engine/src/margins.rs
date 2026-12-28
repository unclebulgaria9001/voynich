//! Pass marks, in nats a sign. They were set on made-up books only: about twice the largest lead reached by any book
//! with no message, or by a planted book that was read wrongly, and never under 0.03. The no-message books were the
//! first four kinds of Round 29: 20 of 20,000 signs and 12 of 2,000. A short book gives luck more room.
//! A family run with much more effort than the default needs its mark checked again: more keys mean more lucky hits.
use crate::beside::{Beside, Way};
use crate::bell::{Family, Verdict};
use crate::names::Named;

pub fn margin(f: &Family, signs: usize) -> f64 {
    let short = signs < 10_000;
    match f.name.as_str() {
        // plain streams: the largest leads of a wrong reading were 0.17, 0.21 and 0.40 in 100 to 500 signs
        "one-run" if signs < 1_500 => 0.34,
        "groups-run" | "parts" if signs < 1_500 => 0.80,
        // the other searches were not tried on so little text, so they get the mark of `several-run`
        _ if signs < 1_500 => 0.42,
        // the two freest searches: the largest wrong leads were 0.092 and 0.080 in short books
        "parts" | "groups-run" if short => 0.19,
        // in long ones 0.071 and 0.049, both on unseen no-message books: `parts` got past an earlier mark of 0.07
        "parts" => 0.15,
        "groups-run" => 0.10,
        // spaces ignored: 0.021 in short books
        n if short && n.ends_with("-run") => 0.05,
        _ => 0.03,
    }
}
/// A reading counts only if the kept-back half beats every scramble by the margin.
pub fn reads(v: &Verdict) -> bool {
    v.lead_gain() >= margin(&v.family, v.signs)
}

/// Names count only if the left-out pages beat every wrong-page run by this much (nats), and also read as language.
pub const NAMES: f64 = 5.0;
pub fn named(v: &Named) -> bool {
    v.lead() >= NAMES && v.gain >= 0.03
}

/// Key beside the text: how far the right side words must beat every wrong dealing (nats a symbol). About twice the
/// largest lead of made-up books whose side words were not the key: 0.48, and for picked tables 0.33 with 20 passages or
/// more, but 2.70 with fewer.
pub fn beside_mark(way: Way, passages: usize) -> f64 {
    match way {
        Way::Pick if passages < 20 => 5.4,
        Way::Pick => 0.65,
        _ => 1.0,
    }
}
pub fn beside(v: &Beside) -> bool {
    v.lead() >= beside_mark(v.way, v.passages)
}
