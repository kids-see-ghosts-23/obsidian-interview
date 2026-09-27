---
title: "Design a Payment System like Stripe"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/payment-system
course: system-design
scraped: 2026-09-12
---

# Design a Payment System like Stripe

Premium video

Sign in & purchase Premium to watch the full video.

### Understanding the Problem

**📸 What is [Stripe](https://www.stripe.com/)?**
Payment processing systems like Stripe allow business (referred to throughout this breakdown as merchants) to accept payment from customers, without having to build their own payment processing infrastructure. Customer input their payment details on the merchant's website, and the merchant sends the payment details to Stripe. Stripe then processes the payment and returns the result to the merchant.

#### Functional Requirements

**Core Requirements**

1. Merchants should be able to initiate payment requests (charge a customer for a specific amount).
2. Users should be able to pay for products with credit/debit cards.
3. Merchants should be able to view status updates for payments (e.g., pending, success, failed).

**Below the line (out of scope):**

- Customers should be able to save payment methods for future use.
- Merchants should be able to issue full or partial refunds.
- Merchants should be able to view transaction history and reports.
- Support for alternative payment methods (e.g., bank transfers, digital wallets).
- Handling recurring payments (subscriptions).
- Payouts to merchants.

What are the non-functional requirements?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

Before defining your non-functional requirements in an interview, it's wise to inquire about the scale of the system as this will have a meaningful impact on your design. In this case, we'll be looking at a system handling about 10,000 transactions per second (TPS) at peak load.
