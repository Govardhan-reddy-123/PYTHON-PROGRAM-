{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "a7bba290-cb99-4c6c-8bd4-5122df8e0179",
   "metadata": {},
   "source": [
    "### atm pin check the correct pin is 1234 with 3 attempts print acess granted or crad blocked\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "37cca7d3-d344-4f8a-aaa9-adf850f74659",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "enter pin 7633\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "pin is wrong\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "enter pin 8374\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "pin is wrong\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "enter pin 4822\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "your card is blocked\n"
     ]
    }
   ],
   "source": [
    "pin =1234\n",
    "attempts =3\n",
    "while attempts >0:\n",
    "    inputs= int(input(\"enter pin\"))\n",
    "    if inputs == pin :\n",
    "        print(\"succesfull\")\n",
    "        break\n",
    "    elif attempts==1:\n",
    "        print(\"your card is blocked\")\n",
    "    else :\n",
    "        print(\"pin is wrong\")\n",
    "    attempts-=1\n",
    "\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a25515f1-7a2c-4dba-85f2-911c107f7de1",
   "metadata": {},
   "source": [
    "### star patterns : a triangle of 5 rows and the upside down "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "4f42ac34-4414-4315-a466-dba443a6b50e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "*\n",
      "**\n",
      "***\n",
      "****\n",
      "*****\n"
     ]
    }
   ],
   "source": [
    "for i in range (1,6):\n",
    "    print(\"*\" * i )\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "696f565f-0ead-410a-b9b8-e730807d58a7",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "*****\n",
      "****\n",
      "***\n",
      "**\n",
      "*\n"
     ]
    }
   ],
   "source": [
    "for i in range (5,0,-1):\n",
    "    print(\"*\"*i)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "4b4982b4-9dc8-44b4-81bf-f0551d0d2042",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2c99bc9a-628e-47e5-b470-17e7cafeac85",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.4"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
