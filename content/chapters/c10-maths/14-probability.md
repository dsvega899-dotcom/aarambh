---
title: Probability
chapter: 14
summary: The classical (theoretical) definition of probability for equally likely outcomes, how it differs from the experimental probability of Class IX, elementary events, sure and impossible events, the range 0 ≤ P(E) ≤ 1, complementary events and P(E) + P(not E) = 1, and problems on coins, dice, playing cards, balls in a bag, two dice and geometric probability. NCERT Class 10 Mathematics, Chapter 14, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 14, current rationalised book), in book order:

- ✅ Chapter opening · quotation on the importance of probability
- ✅ 14.1 Probability — A Theoretical Approach · fair coin and random toss · equally likely outcomes (and an experiment where they are not) · experimental (empirical) probability from Class IX · theoretical (classical) probability and Laplace · Examples 1–2 · elementary events and their sum (Remarks) · Example 3 · complementary events, P(not E) = 1 − P(E) · impossible and sure events · 0 ≤ P(E) ≤ 1 · a deck of playing cards · Example 4 · Examples 5–9 · Examples 10–11 (geometric probability, not from the examination point of view) · Examples 12–13 (shirts; two dice and the 36 outcomes) · historical note (Cardan, Bernoulli, de Moivre, Laplace)
- ✅ 14.2 Summary · A Note to the Reader (experimental versus theoretical probability)
- ✅ All NCERT exercise questions solved (Exercise 14.1, Questions 1–25; Question 20 is not from the examination point of view)

> **CBSE 2026-27:** Probability is in the unit "Statistics and Probability" (11 marks in the recent CBSE scheme, shared with Chapter 13; check the 2026-27 syllabus PDF for the final split). The syllabus lists only the **classical definition of probability** and simple problems on finding the probability of an event. Examples 10 and 11 and Exercise Question 20 (probability from lengths and areas) are marked in NCERT as **not from the examination point of view**; they are solved here for understanding.

![A probability scale from 0 (impossible) to 1 (sure), with events of probability 1/6, 1/2 and 3/4 marked](diagrams/c10-maths/ch14-probability-scale.svg)

## 14.1 Probability — A Theoretical Approach

### Fair coins, random tosses and equally likely outcomes

Suppose a coin is tossed **at random**. A coin is called **fair** (or **unbiased**) if it is symmetrical, so there is no reason for it to land more often on one side than the other. A toss is **random** when the coin is allowed to fall freely, without any interference. (We ignore the rare case of a coin standing on its edge, for example on sand.)

- A coin has two possible **outcomes**: head (H) or tail (T). We have no reason to expect one more than the other, so we say the two outcomes are **equally likely**.
- A fair die thrown once has six outcomes, 1, 2, 3, 4, 5, 6, and they are equally likely.

**Not every experiment has equally likely outcomes.** Suppose a bag has 4 red balls and 1 blue ball, and you draw one ball without looking. The two outcomes "red" and "blue" are **not** equally likely: red is more likely, since there are more red balls. (Each individual ball, though, is equally likely to be drawn.) In this chapter, every experiment is assumed to have equally likely outcomes unless stated otherwise.

### Experimental and theoretical probability

In Class IX you met the **experimental** (or **empirical**) probability of an event E:

P(E) = (number of trials in which E happened) ÷ (total number of trials)

This needs the experiment to be actually performed, often many times, and the answer is only an estimate. Sometimes repeating an experiment is too costly or impossible (for example, launching a satellite to see whether it fails, or waiting for earthquakes). So we use a **theoretical** approach that works out the probability from assumptions, without doing the experiment.

**Theoretical (classical) probability.** If an experiment has equally likely outcomes, the theoretical probability of an event E is

**P(E) = (number of outcomes favourable to E) ÷ (number of all possible outcomes of the experiment)**

This definition was given by the French mathematician **Pierre-Simon Laplace** in **1795**. From now on, "probability" in this chapter means theoretical probability.

**Example 1.** Find the probability of getting a head when a coin is tossed once. Also find the probability of getting a tail.

*Solution.* There are 2 equally likely outcomes, H and T.

Let E be "getting a head". Only 1 outcome (H) is favourable, so P(E) = P(head) = **1/2**.

Let F be "getting a tail". Similarly P(F) = P(tail) = **1/2**.

**Example 2.** A bag contains a red ball, a blue ball and a yellow ball, all of the same size. Kritika takes out a ball from the bag without looking into it. What is the probability that she takes out (i) the yellow ball? (ii) the red ball? (iii) the blue ball?

*Solution.* "Without looking" means each of the 3 balls is equally likely to be drawn. Let Y, R, B be the events of drawing the yellow, red and blue ball. Each has 1 favourable outcome out of 3.

(i) P(Y) = **1/3**  (ii) P(R) = **1/3**  (iii) P(B) = **1/3**

**Remarks.**

1. An event having **only one outcome** of the experiment is called an **elementary event**. In Example 1, "head" and "tail" are elementary events; in Example 2, Y, R and B are elementary events.
2. In Example 1, P(H) + P(T) = 1/2 + 1/2 = 1. In Example 2, P(Y) + P(R) + P(B) = 1/3 + 1/3 + 1/3 = 1. In general, **the sum of the probabilities of all the elementary events of an experiment is 1**.

**Example 3.** Suppose we throw a die once. (i) What is the probability of getting a number greater than 4? (ii) What is the probability of getting a number less than or equal to 4?

*Solution.* There are 6 equally likely outcomes: 1, 2, 3, 4, 5, 6.

(i) Let E be "a number greater than 4". Favourable outcomes: 5, 6, that is 2 outcomes. P(E) = 2/6 = **1/3**.

(ii) Let F be "a number less than or equal to 4". Favourable outcomes: 1, 2, 3, 4, that is 4 outcomes. P(F) = 4/6 = **2/3**.

Note that E and F here are **not** elementary events (E has 2 outcomes, F has 4).

### Complementary events

In Example 1, P(head) + P(tail) = 1. In Example 3, P(E) + P(F) = 1/3 + 2/3 = 1. In both cases the second event happens **exactly when the first does not**: if the number is not greater than 4, it must be less than or equal to 4.

The event "E does not happen" is called **not E** and is written Ē. E and Ē are called **complementary events**. Since every outcome is either favourable to E or favourable to Ē (and not both),

**P(E) + P(not E) = 1, so P(Ē) = 1 − P(E).**

### Impossible and sure events

Throw a die once.

- **Getting the number 8.** No face shows 8, so the number of favourable outcomes is 0 and P(8) = 0/6 = **0**. An event that **cannot** happen is an **impossible event**; its probability is **0**.
- **Getting a number less than 7.** Every face (1 to 6) is less than 7, so all 6 outcomes are favourable and P = 6/6 = **1**. An event that is **certain** to happen is a **sure (or certain) event**; its probability is **1**.

**Range of a probability.** The number of favourable outcomes can never be more than the total number of outcomes, and can never be negative. So for every event E,

**0 ≤ P(E) ≤ 1.**

### A deck of playing cards

A standard deck has **52 cards**, in **4 suits** of **13 cards** each: **spades (♠)**, **hearts (♥)**, **diamonds (♦)** and **clubs (♣)**. Spades and clubs are **black**; hearts and diamonds are **red**. Each suit has an ace, a king, a queen, a jack, and the numbers 10, 9, 8, 7, 6, 5, 4, 3, 2. Kings, queens and jacks are called **face cards** (so there are 3 × 4 = 12 face cards).

| Cards in a deck | Number |
|---|---|
| Total | 52 |
| Each suit | 13 |
| Red cards (hearts + diamonds) | 26 |
| Black cards (spades + clubs) | 26 |
| Aces (also each of kings, queens, jacks, and each number) | 4 |
| Face cards (K, Q, J of 4 suits) | 12 |
| Red face cards | 6 |

**Example 4.** One card is drawn from a well-shuffled deck of 52 cards. Calculate the probability that the card will (i) be an ace, (ii) not be an ace.

*Solution.* Well-shuffling makes all 52 outcomes equally likely.

(i) There are 4 aces. Let E be "the card is an ace". P(E) = 4/52 = **1/13**.

(ii) Let F be "the card is not an ace". There are 52 − 4 = 48 such cards, so P(F) = 48/52 = **12/13**.

*Remark:* F is the complement of E, so we could also write P(F) = 1 − P(E) = 1 − 1/13 = 12/13.

**Example 5.** Two players, Sangeeta and Reshma, play a tennis match. The probability of Sangeeta winning the match is 0.62. What is the probability of Reshma winning the match?

*Solution.* Let S and R be the events that Sangeeta wins and that Reshma wins. A tennis match has a winner, so Reshma wins exactly when Sangeeta does not: R is the complement of S.

P(R) = 1 − P(S) = 1 − 0.62 = **0.38**.

**Example 6.** Savita and Hamida are friends. What is the probability that both will have (i) different birthdays? (ii) the same birthday? (Ignore leap years.)

*Solution.* One of them, say Savita, has her birthday on some day of the year. Hamida's birthday can be any of the 365 days, all equally likely.

(i) Hamida's birthday is different from Savita's on 365 − 1 = 364 of these days. P(different birthdays) = **364/365**.

(ii) P(same birthday) = 1 − 364/365 = **1/365**. (Directly: only 1 day matches.)

**Example 7.** There are 40 students in Class X of a school, of whom 25 are girls and 15 are boys. The class teacher has to select one student as class representative. She writes the name of each student on a separate card, the cards being identical. She puts the cards in a bag and stirs them thoroughly. She then draws one card from the bag. What is the probability that the name written on the card is the name of (i) a girl? (ii) a boy?

*Solution.* There are 40 equally likely outcomes.

(i) 25 cards carry a girl's name. P(girl) = 25/40 = **5/8**.

(ii) 15 cards carry a boy's name. P(boy) = 15/40 = **3/8**.

*Note:* P(boy) = 1 − P(girl) = 1 − 5/8 = 3/8 gives the same answer.

**Example 8.** A box contains 3 blue, 2 white and 4 red marbles. If a marble is drawn at random from the box, what is the probability that it will be (i) white? (ii) blue? (iii) red?

*Solution.* Total marbles = 3 + 2 + 4 = 9, so 9 equally likely outcomes.

(i) P(white) = **2/9**  (ii) P(blue) = 3/9 = **1/3**  (iii) P(red) = **4/9**

Check: 2/9 + 3/9 + 4/9 = 1.

**Example 9.** Harpreet tosses two different coins (a ₹1 coin and a ₹2 coin) simultaneously. What is the probability that she gets at least one head?

*Solution.* Write the result of the ₹1 coin first. The outcomes are HH, HT, TH, TT: 4 equally likely outcomes. HT (head on ₹1, tail on ₹2) and TH are different outcomes.

"At least one head" happens in HH, HT, TH: 3 outcomes. P(at least one head) = **3/4**.

*Note:* The only outcome with no head is TT, so P(at least one head) = 1 − P(no head) = 1 − 1/4 = 3/4.

**Example 10.** *(Not from the examination point of view.)* In a musical chair game, the person playing the music has been advised to stop playing the music at any time within 2 minutes after she starts playing. What is the probability that the music will stop within the first half-minute after starting?

*Solution.* Here the outcomes are all the instants of time between 0 and 2 minutes, a whole interval of numbers, not a finite list. Since every instant is equally likely, probability is measured by length of time.

Favourable part: the first half-minute, length 1/2 minute. Whole range: 2 minutes.

P(music stops in the first half-minute) = (1/2) ÷ 2 = **1/4**.

**Example 11.** *(Not from the examination point of view.)* A missing helicopter is reported to have crashed somewhere in a rectangular region of 4.5 km by 9 km. Inside this region there is a lake of 2.5 km by 3 km. What is the probability that the helicopter crashed in the lake?

*Solution.* The helicopter is equally likely to have crashed at any point of the region, so probability is measured by area.

Area of the whole region = 4.5 × 9 = 40.5 km². Area of the lake = 2.5 × 3 = 7.5 km².

P(crash in the lake) = 7.5/40.5 = 75/405 = **5/27**.

**Example 12.** A carton consists of 100 shirts, of which 88 are good, 8 have minor defects and 4 have major defects. Jimmy, a trader, will accept only the shirts which are good, but Sujatha, another trader, will reject only the shirts which have major defects. One shirt is drawn at random from the carton. What is the probability that (i) it is acceptable to Jimmy? (ii) it is acceptable to Sujatha?

*Solution.* There are 100 equally likely outcomes.

(i) Jimmy accepts the 88 good shirts. P(acceptable to Jimmy) = 88/100 = **0.88**.

(ii) Sujatha accepts all except the 4 with major defects: 88 + 8 = 96 shirts. P(acceptable to Sujatha) = 96/100 = **0.96**.

**Example 13.** Two dice, one blue and one grey, are thrown at the same time. Write down all the possible outcomes. What is the probability that the sum of the two numbers appearing on the top of the dice is (i) 8? (ii) 13? (iii) less than or equal to 12?

*Solution.* Write each outcome as an ordered pair (number on blue die, number on grey die). The blue die can show any of 1 to 6, and for each of these the grey die can show any of 1 to 6, so there are 6 × 6 = **36** equally likely outcomes. Note that (1, 4) and (4, 1) are different outcomes: in the first, the blue die shows 1; in the second, it shows 4.

![The 36 outcomes of throwing a blue die and a grey die, with the five outcomes giving a sum of 8 shaded](diagrams/c10-maths/ch14-two-dice-grid.svg)

(i) Sum 8: (2, 6), (3, 5), (4, 4), (5, 3), (6, 2), that is 5 outcomes. P(sum 8) = **5/36**.

(ii) The largest possible sum is 6 + 6 = 12, so no outcome gives 13. P(sum 13) = 0/36 = **0** (an impossible event).

(iii) Every sum is at most 12, so all 36 outcomes are favourable. P(sum ≤ 12) = 36/36 = **1** (a sure event).

### A little history

Probability began with games of chance. In the 16th century the Italian mathematician and physician **J. Cardan** wrote a book on games of chance. Later, **James Bernoulli**, **A. de Moivre** and **Pierre-Simon Laplace** made major contributions. Laplace's **Théorie Analytique des Probabilités** (1812) is regarded as the greatest single contribution to the subject by one person. Today probability is used widely in biology, economics, genetics, physics, sociology and many other fields.

## 14.2 Summary

1. **Theoretical (classical) probability** of an event E: P(E) = (number of outcomes favourable to E) ÷ (number of all possible outcomes), when the outcomes are **equally likely**.
2. The probability of a **sure (certain) event** is **1**.
3. The probability of an **impossible event** is **0**.
4. For every event E, **0 ≤ P(E) ≤ 1**.
5. An event with **only one outcome** is an **elementary event**. The sum of the probabilities of all the elementary events of an experiment is **1**.
6. For any event E, **P(E) + P(Ē) = 1**, where Ē is "not E". E and Ē are **complementary events**.

**A note to the reader.** Experimental (empirical) probability is based on **what actually happened** when the experiment was done; theoretical probability **predicts** what should happen, based on assumptions such as equally likely outcomes. As the number of trials of an experiment increases, the experimental probability is expected to come closer and closer to the theoretical probability.

## Key facts at a glance

| Experiment | Total outcomes | Useful facts |
|---|---|---|
| One coin | 2 | H, T |
| Two coins | 4 | HH, HT, TH, TT |
| Three coins | 8 | HHH, HHT, HTH, THH, HTT, THT, TTH, TTT |
| One die | 6 | primes 2, 3, 5; evens 2, 4, 6 |
| Two dice | 36 | sum 7 has the most outcomes (6); sums 2 and 12 have 1 each |
| One card from a deck | 52 | 4 suits × 13; 12 face cards; 26 red, 26 black |

## Common mistakes

- Treating outcomes as equally likely when they are not, for example saying the three results "two heads, two tails, one of each" for two coins each have probability 1/3 (see Exercise Question 25).
- Forgetting that (2, 5) and (5, 2) are different outcomes when two dice are thrown.
- Giving an answer greater than 1, or negative: a quick sign that something has gone wrong.
- Not reducing the total after an item is taken out and **not replaced** (Exercise Questions 15 and 17).
- Mixing up "at least one" (one or more) with "exactly one". Using 1 − P(none) is often the quickest way for "at least one".
- Counting the face cards as including the ace. Face cards are only kings, queens and jacks.

## NCERT exercise solutions

### Exercise 14.1

**1.** Complete the following statements:

(i) Probability of an event E + probability of the event "not E" = ______.

(ii) The probability of an event that cannot happen is ______. Such an event is called ______.

(iii) The probability of an event that is certain to happen is ______. Such an event is called ______.

(iv) The sum of the probabilities of all the elementary events of an experiment is ______.

(v) The probability of an event is greater than or equal to ______ and less than or equal to ______.

*Solution.* (i) **1** (ii) **0**; an **impossible event** (iii) **1**; a **sure** (or certain) **event** (iv) **1** (v) **0** and **1**.

**2.** Which of the following experiments have equally likely outcomes? Explain.

(i) A driver attempts to start a car. The car starts or does not start.

(ii) A player attempts to shoot a basketball. She or he shoots or misses the shot.

(iii) A trial is made to answer a true–false question. The answer is right or wrong.

(iv) A baby is born. It is a boy or a girl.

*Solution.*

(i) **Not equally likely.** Whether the car starts depends on its condition (battery, fuel, engine); normally a car starts far more often than not.

(ii) **Not equally likely.** The result depends on the player's skill and practice, so scoring and missing do not have equal chances.

(iii) **Equally likely.** If the answer is a pure guess, right and wrong each have the same chance.

(iv) **Equally likely.** A baby is (for practical purposes) as likely to be a boy as a girl.

**3.** Why is tossing a coin considered to be a fair way of deciding which team should get the ball at the beginning of a football game?

*Solution.* A coin toss has only two outcomes, head and tail, and for a fair coin tossed at random they are **equally likely**: each has probability 1/2. So neither team has any advantage, and the result cannot be predicted or controlled. That is why it is a fair way to decide.

**4.** Which of the following cannot be the probability of an event? (A) 2/3 (B) −1.5 (C) 15% (D) 0.7

*Solution.* A probability must satisfy 0 ≤ P(E) ≤ 1. Here 2/3, 15% = 0.15 and 0.7 all lie between 0 and 1, but −1.5 is negative. So **(B) −1.5** cannot be a probability.

**5.** If P(E) = 0.05, what is the probability of "not E"?

*Solution.* P(not E) = 1 − P(E) = 1 − 0.05 = **0.95**.

**6.** A bag contains lemon flavoured candies only. Malini takes out one candy without looking into the bag. What is the probability that she takes out (i) an orange flavoured candy? (ii) a lemon flavoured candy?

*Solution.* (i) There are no orange candies, so this is an impossible event: P(orange) = **0**.

(ii) Every candy is lemon flavoured, so this is a sure event: P(lemon) = **1**.

**7.** It is given that in a group of 3 students, the probability of 2 students not having the same birthday is 0.992. What is the probability that the 2 students have the same birthday?

*Solution.* "Having the same birthday" is the complement of "not having the same birthday".

P(same birthday) = 1 − 0.992 = **0.008**.

**8.** A bag contains 3 red balls and 5 black balls. A ball is drawn at random from the bag. What is the probability that the ball drawn is (i) red? (ii) not red?

*Solution.* Total balls = 3 + 5 = 8.

(i) P(red) = **3/8**  (ii) P(not red) = 1 − 3/8 = **5/8** (these are the 5 black balls).

**9.** A box contains 5 red marbles, 8 white marbles and 4 green marbles. One marble is taken out of the box at random. What is the probability that the marble taken out will be (i) red? (ii) white? (iii) not green?

*Solution.* Total marbles = 5 + 8 + 4 = 17.

(i) P(red) = **5/17**  (ii) P(white) = **8/17**  (iii) P(not green) = 1 − 4/17 = **13/17**.

**10.** A piggy bank contains hundred 50 p coins, fifty ₹1 coins, twenty ₹2 coins and ten ₹5 coins. If it is equally likely that one of the coins will fall out when the bank is turned upside down, what is the probability that the coin (i) will be a 50 p coin? (ii) will not be a ₹5 coin?

*Solution.* Total coins = 100 + 50 + 20 + 10 = 180.

(i) P(50 p coin) = 100/180 = **5/9**.

(ii) Coins that are not ₹5 coins = 180 − 10 = 170. P(not a ₹5 coin) = 170/180 = **17/18**.

**11.** Gopi buys a fish from a shop for his aquarium. The shopkeeper takes out one fish at random from a tank containing 5 male fish and 8 female fish. What is the probability that the fish taken out is a male fish?

*Solution.* Total fish = 5 + 8 = 13. P(male fish) = **5/13**.

**12.** A game of chance consists of spinning an arrow which comes to rest pointing at one of the numbers 1, 2, 3, 4, 5, 6, 7, 8, and these are equally likely outcomes. What is the probability that it will point at (i) 8? (ii) an odd number? (iii) a number greater than 2? (iv) a number less than 9?

*Solution.* There are 8 equally likely outcomes.

(i) P(8) = **1/8**.

(ii) Odd numbers: 1, 3, 5, 7, that is 4. P(odd) = 4/8 = **1/2**.

(iii) Numbers greater than 2: 3, 4, 5, 6, 7, 8, that is 6. P = 6/8 = **3/4**.

(iv) All 8 numbers are less than 9. P = 8/8 = **1** (a sure event).

**13.** A die is thrown once. Find the probability of getting (i) a prime number; (ii) a number lying between 2 and 6; (iii) an odd number.

*Solution.* There are 6 equally likely outcomes: 1, 2, 3, 4, 5, 6.

(i) Primes: 2, 3, 5. P(prime) = 3/6 = **1/2**. (1 is not a prime number.)

(ii) Numbers between 2 and 6: 3, 4, 5. P = 3/6 = **1/2**.

(iii) Odd numbers: 1, 3, 5. P(odd) = 3/6 = **1/2**.

**14.** One card is drawn from a well-shuffled deck of 52 cards. Find the probability of getting (i) a king of red colour (ii) a face card (iii) a red face card (iv) the jack of hearts (v) a spade (vi) the queen of diamonds.

*Solution.* There are 52 equally likely outcomes.

(i) Red kings: king of hearts, king of diamonds = 2. P = 2/52 = **1/26**.

(ii) Face cards: 3 in each suit × 4 suits = 12. P = 12/52 = **3/13**.

(iii) Red face cards: 3 in hearts + 3 in diamonds = 6. P = 6/52 = **3/26**.

(iv) There is only 1 jack of hearts. P = **1/52**.

(v) Spades: 13. P = 13/52 = **1/4**.

(vi) There is only 1 queen of diamonds. P = **1/52**.

**15.** Five cards — the ten, jack, queen, king and ace of diamonds — are well-shuffled with their face downwards. One card is then picked up at random.

(i) What is the probability that the card is the queen?

(ii) If the queen is drawn and put aside, what is the probability that the second card picked up is (a) an ace? (b) a queen?

*Solution.* (i) 5 equally likely cards, 1 of them the queen. P(queen) = **1/5**.

(ii) After the queen is put aside, 4 cards remain: ten, jack, king, ace.

(a) P(ace) = **1/4**.

(b) No queen is left, so P(queen) = 0/4 = **0** (an impossible event).

**16.** 12 defective pens are accidentally mixed with 132 good ones. It is not possible to just look at a pen and tell whether or not it is defective. One pen is taken out at random from this lot. Determine the probability that the pen taken out is a good one.

*Solution.* Total pens = 12 + 132 = 144. P(good pen) = 132/144 = **11/12**.

**17.** (i) A lot of 20 bulbs contains 4 defective ones. One bulb is drawn at random from the lot. What is the probability that this bulb is defective?
(ii) Suppose the bulb drawn in (i) is not defective and is not replaced. Now one bulb is drawn at random from the rest. What is the probability that this bulb is not defective?

*Solution.* (i) P(defective) = 4/20 = **1/5**.

(ii) A good bulb has been removed, so 19 bulbs remain: 4 defective and 20 − 4 − 1 = 15 good. P(not defective) = **15/19**.

**18.** A box contains 90 discs which are numbered from 1 to 90. If one disc is drawn at random from the box, find the probability that it bears (i) a two-digit number (ii) a perfect square number (iii) a number divisible by 5.

*Solution.* There are 90 equally likely outcomes.

(i) Two-digit numbers from 10 to 90: 90 − 9 = 81. P = 81/90 = **9/10**.

(ii) Perfect squares: 1, 4, 9, 16, 25, 36, 49, 64, 81, that is 9. P = 9/90 = **1/10**.

(iii) Multiples of 5: 5, 10, …, 90, that is 90 ÷ 5 = 18. P = 18/90 = **1/5**.

**19.** A child has a die whose six faces show the letters A, B, C, D, E, A. The die is thrown once. What is the probability of getting (i) A? (ii) D?

*Solution.* There are 6 equally likely faces.

(i) Two faces show A. P(A) = 2/6 = **1/3**.

(ii) One face shows D. P(D) = **1/6**.

**20.** *(Not from the examination point of view.)* Suppose you drop a die at random on a rectangular region of 3 m by 2 m. What is the probability that it will land inside a circle with diameter 1 m?

*Solution.* Every point of the rectangle is equally likely, so probability is measured by area.

Area of rectangle = 3 × 2 = 6 m². Radius of circle = 0.5 m, so its area = π × (0.5)² = π/4 m².

P(lands inside the circle) = (π/4) ÷ 6 = **π/24** (about 0.131).

**21.** A lot consists of 144 ball pens of which 20 are defective and the others are good. Nuri will buy a pen if it is good, but will not buy it if it is defective. The shopkeeper draws one pen at random and gives it to her. What is the probability that (i) she will buy it? (ii) she will not buy it?

*Solution.* Good pens = 144 − 20 = 124.

(i) P(she buys it) = P(good) = 124/144 = **31/36**.

(ii) P(she does not buy it) = 1 − 31/36 = **5/36** (= 20/144).

**22.** Refer to Example 13. (i) Complete the following table:

| Event: sum on 2 dice | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Probability | 1/36 | | | | | | 5/36 | | | | 1/36 |

(ii) A student argues that "there are 11 possible outcomes 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 and 12. Therefore, each of them has a probability 1/11." Do you agree with this argument? Justify your answer.

*Solution.* (i) Count the outcomes from the 36 in the two-dice grid.

| Sum | Favourable outcomes | Number | Probability |
|---|---|---|---|
| 2 | (1, 1) | 1 | 1/36 |
| 3 | (1, 2), (2, 1) | 2 | 2/36 = 1/18 |
| 4 | (1, 3), (2, 2), (3, 1) | 3 | 3/36 = 1/12 |
| 5 | (1, 4), (2, 3), (3, 2), (4, 1) | 4 | 4/36 = 1/9 |
| 6 | (1, 5), (2, 4), (3, 3), (4, 2), (5, 1) | 5 | 5/36 |
| 7 | (1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1) | 6 | 6/36 = 1/6 |
| 8 | (2, 6), (3, 5), (4, 4), (5, 3), (6, 2) | 5 | 5/36 |
| 9 | (3, 6), (4, 5), (5, 4), (6, 3) | 4 | 4/36 = 1/9 |
| 10 | (4, 6), (5, 5), (6, 4) | 3 | 3/36 = 1/12 |
| 11 | (5, 6), (6, 5) | 2 | 2/36 = 1/18 |
| 12 | (6, 6) | 1 | 1/36 |

Check: 1 + 2 + 3 + 4 + 5 + 6 + 5 + 4 + 3 + 2 + 1 = 36, so the probabilities add to 1.

(ii) **No, the argument is wrong.** The 11 sums are not equally likely: the table shows that sum 7 can happen in 6 ways while sum 2 can happen in only 1 way. The classical formula can be used only with equally likely outcomes, which here are the 36 ordered pairs, not the 11 sums.

**23.** A game consists of tossing a one rupee coin 3 times and noting its outcome each time. Hanif wins if all the tosses give the same result, i.e., three heads or three tails, and loses otherwise. Calculate the probability that Hanif will lose the game.

*Solution.* The 8 equally likely outcomes are HHH, HHT, HTH, THH, HTT, THT, TTH, TTT.

Hanif wins in HHH and TTT: 2 outcomes. He loses in the other 6.

P(Hanif loses) = 6/8 = **3/4**. (Or 1 − 2/8 = 3/4.)

**24.** A die is thrown twice. What is the probability that (i) 5 will not come up either time? (ii) 5 will come up at least once? (Hint: throwing a die twice and throwing two dice simultaneously are treated as the same experiment.)

*Solution.* There are 6 × 6 = 36 equally likely outcomes (first throw, second throw).

(i) 5 does not come up either time when each throw shows one of 1, 2, 3, 4, 6: 5 × 5 = 25 outcomes. P = **25/36**.

(ii) "5 at least once" is the complement of (i). P = 1 − 25/36 = **11/36**. (Directly: (5, 1), (5, 2), …, (5, 6) are 6 outcomes, and (1, 5), (2, 5), (3, 5), (4, 5), (6, 5) are 5 more, total 11.)

**25.** Which of the following arguments are correct and which are not correct? Give reasons for your answer.

(i) If two coins are tossed simultaneously there are three possible outcomes — two heads, two tails or one of each. Therefore, for each of these outcomes, the probability is 1/3.

(ii) If a die is thrown, there are two possible outcomes — an odd number or an even number. Therefore, the probability of getting an odd number is 1/2.

*Solution.* (i) **Incorrect.** The equally likely outcomes are HH, HT, TH, TT (4 of them). "One of each" happens in two of them (HT and TH), so P(two heads) = 1/4, P(two tails) = 1/4, and P(one of each) = 2/4 = 1/2. The three results are not equally likely.

(ii) **Correct.** The six equally likely outcomes are 1 to 6; three of them (1, 3, 5) are odd and three (2, 4, 6) are even. So P(odd) = 3/6 = 1/2.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A box contains 100 cards numbered 2 to 101. One card is drawn at random. Find the probability that the number on it is (i) an even number, (ii) a perfect square, (iii) a prime number less than 20.

::: solve
Step: Count the outcomes: the numbers 2 to 101 are 101 − 2 + 1 = 100 cards, all equally likely.
Step: Even numbers 2, 4, …, 100 are 50, so P(even) = 50/100 = 1/2.
Step: Perfect squares 4, 9, 16, 25, 36, 49, 64, 81, 100 are 9, so P = 9/100.
Step: Primes below 20 are 2, 3, 5, 7, 11, 13, 17, 19, which is 8, so P = 8/100 = 2/25.
Answer: The cards bear the numbers 2 to 101, so there are 100 equally likely outcomes. (i) The even numbers are 2, 4, …, 100, which is 50 numbers, so P(even) = 50/100 = 1/2. (ii) The perfect squares are 4, 9, 16, 25, 36, 49, 64, 81 and 100, which is 9 numbers (1 is not on any card), so P(perfect square) = 9/100. (iii) The primes less than 20 are 2, 3, 5, 7, 11, 13, 17 and 19, which is 8 numbers, so P = 8/100 = 2/25.
:::

**Q2.** Two dice are thrown together. Find the probability that (i) the product of the two numbers is a perfect square, (ii) the sum is a multiple of 3, (iii) the two numbers differ by 2.

::: solve
Step: There are 36 equally likely ordered pairs.
Step: Perfect-square products: the six doublets (1, 1) to (6, 6) plus (1, 4) and (4, 1), giving 8 pairs, so P = 8/36 = 2/9.
Step: Sums 3, 6, 9, 12 occur in 2 + 5 + 4 + 1 = 12 ways, so P = 12/36 = 1/3.
Step: Difference 2: (1, 3), (3, 1), (2, 4), (4, 2), (3, 5), (5, 3), (4, 6), (6, 4) give 8 pairs, so P = 2/9.
Answer: Throwing two dice gives 36 equally likely outcomes. (i) The product is a perfect square for the six doublets (1, 1), (2, 2), …, (6, 6), whose products are squares, and for (1, 4) and (4, 1), product 4; that is 8 outcomes, so P = 8/36 = 2/9. (ii) The sum is a multiple of 3 when it is 3, 6, 9 or 12, which happens in 2 + 5 + 4 + 1 = 12 ways, so P = 12/36 = 1/3. (iii) The numbers differ by 2 in (1, 3), (3, 1), (2, 4), (4, 2), (3, 5), (5, 3), (4, 6), (6, 4), that is 8 ways, so P = 8/36 = 2/9.
:::

### Long answer question (5 marks)

**Q3.** A box contains 20 discs, some red and the rest blue. Let x be the number of red discs. (i) Write the probability of drawing a red disc in terms of x. (ii) When 10 more red discs are put into the box, the probability of drawing a red disc becomes 1.5 times what it was. Find x. (iii) Find the probability of drawing a blue disc from the box before and after the red discs were added, and explain why it went down.

::: solve
Step: Originally there are 20 discs, x of them red, so P(red) = x/20.
Step: After adding 10 red discs there are 30 discs, x + 10 of them red, so P(red) = (x + 10)/30.
Step: Given (x + 10)/30 = 1.5 × x/20 = 3x/40. Cross-multiply: 40(x + 10) = 90x, so 50x = 400 and x = 8.
Step: Before: blue = 12 of 20, P(blue) = 3/5. After: blue = 12 of 30, P(blue) = 2/5.
Step: Check: P(red) was 8/20 = 2/5 and became 18/30 = 3/5, which is 1.5 × 2/5.
Answer: (i) The box has 20 discs, each equally likely to be drawn, and x of them are red. So P(red) = x/20. After 10 more red discs are put in, the box holds 30 discs, of which x + 10 are red, so the new probability of a red disc is (x + 10)/30.
Answer: (ii) We are told that the new probability is 1.5 times the old one: (x + 10)/30 = 1.5 × (x/20) = 3x/40. Cross-multiplying, 40(x + 10) = 30 × 3x, that is 40x + 400 = 90x, so 50x = 400 and x = 8. Check: earlier P(red) = 8/20 = 2/5; now P(red) = 18/30 = 3/5, and 3/5 is indeed 1.5 × 2/5. So the box had 8 red discs and 12 blue discs.
Answer: (iii) "Blue" is the complement of "red". Before the change, P(blue) = 12/20 = 3/5 (equivalently 1 − 2/5). After the change, P(blue) = 12/30 = 2/5 (equivalently 1 − 3/5). The number of blue discs stayed at 12, but the total number of discs rose from 20 to 30, so blue discs became a smaller share of the box and the probability of drawing one fell from 3/5 to 2/5. In each case P(red) + P(blue) = 1, as it must for complementary events.
:::

## Practice questions

1. If P(E) = 0.37, find P(not E). *(1 mark)*
2. Which of these cannot be a probability: 0, 3/4, 1.01, 25%? *(1 mark)*
3. A letter is chosen at random from the letters of the word PROBABILITY. Find the probability that it is (i) B, (ii) a vowel. *(2 marks)*
4. What is the probability that a leap year, chosen at random, has 53 Sundays? *(2 marks)*
5. One card is drawn from a well-shuffled deck of 52 cards. Find the probability that it is neither a king nor a heart. *(2 marks)*
6. A number x is chosen at random from −3, −2, −1, 0, 1, 2, 3. Find the probability that x² ≤ 4. *(2 marks)*
7. Three coins are tossed together. Find the probability of getting (i) exactly two heads, (ii) at least two heads, (iii) at most one tail. *(3 marks)*
8. Two dice are thrown at the same time. Find the probability that (i) the sum is a prime number, (ii) a doublet appears. *(3 marks)*
9. Two dice are thrown together. Find the probability that (i) the product of the numbers is greater than 20, (ii) the product is odd, (iii) the sum is 10 or more, (iv) the two numbers are different. *(5 marks)*
10. **Case study.** At a school fair, 500 lucky-draw tickets numbered 1 to 500 are sold and one ticket is drawn at random. (i) Find the probability that the number is a multiple of 7. (ii) Find the probability that it is a perfect square. (iii) Find the probability that it does not end in 0. *(4 marks)*

### Answers

1. P(not E) = 1 − 0.37 = **0.63**.
2. **1.01**, since a probability cannot exceed 1. (25% = 0.25 is allowed.)
3. PROBABILITY has 11 letters: P, R, O, B, A, B, I, L, I, T, Y. (i) B occurs twice: **2/11**. (ii) Vowels O, A, I, I: **4/11**.
4. A leap year has 366 days = 52 weeks + 2 days. The 2 extra days can be (Sun, Mon), (Mon, Tue), (Tue, Wed), (Wed, Thu), (Thu, Fri), (Fri, Sat), (Sat, Sun): 7 equally likely cases, 2 of which contain a Sunday. P = **2/7**.
5. Kings or hearts: 13 hearts + 3 other kings = 16 cards. Neither: 52 − 16 = 36. P = 36/52 = **9/13**.
6. x² ≤ 4 for x = −2, −1, 0, 1, 2: 5 of 7 values. P = **5/7**.
7. 8 outcomes. (i) HHT, HTH, THH: **3/8**. (ii) those three plus HHH: 4/8 = **1/2**. (iii) at most one tail is the same as at least two heads: **1/2**.
8. (i) Prime sums 2, 3, 5, 7, 11 occur in 1 + 2 + 4 + 6 + 2 = 15 ways: 15/36 = **5/12**. (ii) Doublets (1, 1) to (6, 6): 6/36 = **1/6**.
9. (i) Products above 20: (4, 6), (6, 4), (5, 5), (5, 6), (6, 5), (6, 6) = 6: **1/6**. (ii) Odd products need both numbers odd: 3 × 3 = 9 ways: 9/36 = **1/4**. (iii) Sums 10, 11, 12: 3 + 2 + 1 = 6 ways: **1/6**. (iv) Not a doublet: 1 − 6/36 = **5/6**.
10. (i) Multiples of 7 up to 500: 7 × 71 = 497, so 71 tickets: **71/500**. (ii) Squares 1², 2², …, 22² (22² = 484, 23² = 529 is too big): 22 tickets, 22/500 = **11/250**. (iii) 50 numbers end in 0 (10, 20, …, 500), so 450 do not: 450/500 = **9/10**.
