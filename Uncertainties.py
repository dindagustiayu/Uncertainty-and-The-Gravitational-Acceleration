{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "212c257a-97f8-4a5f-82e1-d532ffc7d3cf",
   "metadata": {},
   "source": [
    " ---\n",
    "title: \"Uncertainty and The Gravitational Acceleration\"\n",
    "date: \"2026-2-23\"\n",
    "categories: [Python 3, Jupyter Notebook, Numpy, Matplotlib, Uncertainty]\n",
    "---"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a57bb6f7-cc9d-43ba-a37d-d118d774cb10",
   "metadata": {},
   "source": [
    "[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "d5dc54db-2bd3-439a-a1b5-557aa57e5aab",
   "metadata": {},
   "source": [
    "# Propagation of Uncertainty\n",
    "Propagation of Error (or Propagation if Uncertainty) is defined as the effects on a function by a variable's uncertainty. It is a calculus derived statistical calculation designed to combine uncertainties from multiple variables to provide an accurate measurement of uncertainty.\n",
    "\n",
    "## Why we need calculate error propagation\n",
    "It's common for errors when combining many uncertain values or usinh calculations that amplify small differences (like multipication, division, or exponentation). Consequently, the final result can be much less precise than the original measurement error values suggest.\n",
    "\n",
    "Understanding error propagation helps us avoid overconfidence in results and recognize when further precision in measurement is necessary.\n",
    "\n",
    "## Formula for error propagation\n",
    "If the uncertainties (random errors) in the measured quantities, $p,\\;q,\\;r,...$ can be assumed to be _uncorrelated_, a common approach is to propagate their uncertainties into an uncertainty in the function $y=y(p,\\;q,\\;r,...)$ with the formula:\n",
    "\n",
    "<p align='center'>\n",
    "    $$\\sigma_y=\\sqrt{\\left (\\frac{\\partial y}{\\partial p} \\right)^2 \\; \\sigma_p^2 \\;+\\; \\left (\\frac{\\partial y}{\\partial q} \\right)^2 \\; \\sigma_q^2 \\;+\\; \\left (\\frac{\\partial y}{\\partial r} \\right)^2 \\; \\sigma_r^2 \\;+\\;...}$$ </p>\n",
    "    \n",
    "This is effectively the first non-zero term in a multivariate Taylor series expansion of the variances, $\\sigma_{i}^2$, and is therefore only approximate: For highly non-linear functions $y$ it might be expected to give flawed results.\n",
    "\n",
    "This approach assumes that:\n",
    "- The input variables are independent of each other.\n",
    "- The errors are random and normally distributed.\n",
    "- The function $y$ is differentiable with respect to each quantities $(p,\\; q,\\; r,...)$\n",
    "\n",
    "## Error propagation worked example\n",
    "## P20.1 Case study: Random uncertainties\n",
    "Use the equation above to show that the uncorrelated random uncertainties, $\\sigma p$, $\\sigma q$ and $\\sigma x$ in the paramters $p,\\; q$ and $x$ propagate into an uncertainty in the following functions of $y$ as follows (the quantities $a,\\; b$ and $c$ may be assumed to be precisely known):\n",
    "\n",
    "1. If you measure $y=ap\\pm bq \\; \\Rightarrow \\; \\sigma y = \\sqrt{a^2 \\sigma_p^2 + b^2 \\sigma_q^2}$\n",
    "   <p align='center'>\n",
    "        $$\\begin{align} y& = ap \\pm bq \\\\ \\frac{\\partial y}{\\partial p} &= a \\; \\; \\; \\frac{\\partial y}{\\partial q}= \\pm b \\\\ \\sigma_y &=\\sqrt{\\left (\\frac{\\partial y}{\\partial p} \\right)^2 \\; \\sigma_p^2 \\; + \\; \\left(\\frac{\\partial y}{\\partial q} \\right)^2 \\; \\sigma_q^2} \\\\ &= \\sqrt{a^2 \\sigma_p^2 + b^2 \\sigma_q^2} \\end{align} $$\n",
    "    </p>\n",
    "\n",
    "2. If you measure, $y = cpq \\; \\Rightarrow \\; \\sigma_y = |y| \\sqrt{\\left (\\frac{\\sigma_p}{p} \\right)^2 \\; + \\; \\left (\\frac{\\sigma q}{q} \\right)^2}$\n",
    "    <p align='center'>\n",
    "    $$\\begin{align} y& = cpq \\\\ \\frac{\\partial y}{\\partial p} &=cq \\;\\;\\; \\frac{\\partial y}{\\partial q} = cp \\\\ \\sigma_y &= \\sqrt{\\left (\\frac{\\partial y}{\\partial p} \\right)^2 \\; \\sigma_p^2 \\; + \\; \\left (\\frac{\\partial y}{\\partial q} \\right)^2 \\; \\sigma_q^2} \\\\&= \\sqrt{(cq)^2\\; \\sigma_p^2 \\;+\\; (cp)^2\\; \\sigma_q^2} \\\\ &=\\sqrt{c^2 q^2 \\sigma_p^2\\;+\\; c^2 q^2 \\sigma_q^2} \\\\ &=c\\sqrt{p^2 q^2 \\left (\\frac{\\sigma_p}{p} \\right)^2\\;+\\; p^2 q^2 \\left(\\frac{\\sigma_q}{q} \\right)^2} \\\\ &=|cpq| \\sqrt{\\left(\\frac{\\sigma_p}{p} \\right)^2\\; +\\; \\left(\\frac{\\sigma_q}{q} \\right)^2} \\\\ &=|y| \\sqrt{\\left(\\frac{\\sigma_p}{p} \\right)^2\\; +\\; \\left(\\frac{\\sigma_q}{q} \\right)^2}\\end{align}$$\n",
    "    </p>\n",
    "\n",
    "3. If you measure, $y=ln(bx) \\; \\Rightarrow \\; \\sigma_y=\\left |\\frac{a}{x} \\right|\\sigma_x$.\n",
    "\n",
    "    <p align='center'>\n",
    "        $$\\begin{align} y&=ln(bx)\\\\ &=\\frac{\\partial_y}{\\partial_x}= \\frac{a}{x} \\\\ &=\\sqrt{\\left (\\frac{\\partial y}{\\partial x} \\right)^2 \\; \\sigma_x^2} \\\\ &= \\sqrt{\\left (\\frac{a}{x} \\right)^2} \\\\ &=\\left |\\frac{a}{x} \\right| \\; \\sigma_x \\end{align}$$.\n",
    "    </p>\n",
    "\n",
    "4. If you measure, $y=ae^{bx} \\; \\Rightarrow \\; \\sigma_y= |by| \\sigma_x$.\n",
    "\n",
    "   <p align='center'>\n",
    "       $$\\begin{align} y&=ae^{bx} \\\\ y&=abx^{bx} \\\\ &=\\frac{\\partial y}{\\partial x}=by \\\\ \\sigma_y&=\\sqrt{\\left (\\frac{\\partial y}{\\partial x} \\right)^2 \\sigma_x^2} \\\\&=\\sqrt{(by)^2 \\sigma_x^2} \\\\&=|by|\\sigma_x \\end{align}$$\n",
    "   </p>\n",
    "\n",
    "## P20.2 Case study: The gravitational acceleration\n",
    "A novel way to measure the gravitational acceleration, $g$, involves an indirect measurement of the pressure inside a submerged, inverted test tube containing a small amount of water. The experimental set-up proposed by Quiroga et. al.\n",
    "\n",
    "Let the ambient pressure be $p_0$ and the length and cross-sectional area of the test tube be $l_0$ and A, respectively, so that it has a volume $V_0=Al_0$. Treating the $n$ moles of air inside it as an ideal gas at temperature $T$, we have $p_0 V_0=nRT$.\n",
    "\n",
    "When the tube is submerged to a distance $h$, water rises inside it and the air it contains is compressed to a pressure $p_1$ and volume $V_1$, where $p_1 V_1=p_0 V_0$ if the temperature is constant. The new pressure is $p_1=p_0 + \\rho g l_1$, where $\\rho = 1 g\\;cm^-1$ is the water density, $g$ is the gravitational acceleration (to be determined) and $l_1$ is the measured distance from the bulk water surface to the top of the water level in the test tube.\n",
    "\n",
    "The $V_1=A[l_0 - (h-l_1)]$, and so\n",
    "<p align='center'>\n",
    "    $$p_1=\\frac{l_0}{l_0 - (h - l_1)} p_0$$\n",
    "</p>\n",
    "\n",
    "therefore, \n",
    "<p align='center'>\n",
    "    $$\\left [\\frac{l_0}{l_0 - (h-l_1)} - 1 \\right] \\; p_0 = \\rho g l_1 $$\n",
    "</p>\n",
    "\n",
    "That is, if measurement of $l_1$ are made for different submersion depths, $h$, a plot of the lefthand side of this equation againts $l_1$ should yield a straight line with gradient $\\rho g$, from which $g$ can be deduced.\n",
    "\n",
    "Assuming that $\\sigma_h$ and $\\sigma l_1$ (the uncertainties in the measurements of $h$ and $l_1$ respectively) dominate and that they are connected, show that the uncertainty in the quantity,\n",
    "<p align='center'>\n",
    "    $$y=p_1 - p_0 = \\left [\\frac{l_0}{l_0 - (h-l_1)} -1 \\right] \\; p_0=\\rho g l_1$$\n",
    "</p>\n",
    "\n",
    "is\n",
    "<p align='center'>\n",
    "    $$\\sigma_y=\\frac{l_0 p_0}{[l_0 - (h - l_1]^2} \\sqrt{\\sigma_h^2 + \\sigma_{l_1}^2}$$\n",
    "</p>\n",
    "\n",
    "Use the following data to estimate $g$ from a linear least squares fit and the unsertainty in this estimate. Take an average value for $\\sigma_y$, calculated using the above formula.\n",
    "\n",
    "These data were collected on a day with an ambient air pressure of $p_0=1037$ mbar and using a test tube of length 20 cm. Take $\\sigma_h = \\sigma_{l_0} = 1 mm$. these data are given in the file [h and L1.txt]()\n",
    "\n",
    "```\n",
    "    # Measured distance, h and L1, in cm\n",
    "    h\t         L1\n",
    "    29.9\t 29.3\n",
    "    35\t         34.3\n",
    "    39.9\t 39.2\n",
    "    45.1\t 44.5\n",
    "    50\t         49.1\n",
    "    55\t         54\n",
    "    59.9\t 58.7\n",
    "    65\t         64\n",
    "    70.1\t 68.9\n",
    "    74.9\t 73.5\n",
    "    80.1\t 78.6\n",
    "    85.1\t 83.7\n",
    "    90.1\t 88.6\n",
    "    95\t         93.4\n",
    "    \n",
    "```\n",
    "### Step 1: Calculate the uncertainties in the measurements of h and l1\n",
    "<p align='center'>\n",
    "    $$\\begin{align} y &= p_1 - p_0 = \\left [\\frac{l_0}{l_0 - (h -l_1)} \\right] \\; p_0 = \\rho g l_1 \\\\ \\frac{\\partial y}{\\partial h} &=\\frac{l_0 p_0}{[l_0 - (h -l_1)]^2} \\\\ \\frac{\\partial y}{\\partial l_1} &= - \\frac{l_0 p_0}{[l_0 - (h-l_1)]^2} \\\\ \\sigma_y&=\\sqrt{\\left (\\frac{\\partial y}{\\partial h} \\right)^2 \\sigma_h^2\\;+\\; \\left (\\frac{\\partial y}{\\partial l_1} \\right)^2 \\sigma_{l_1^2}} \\\\ &= \\sqrt{\\frac{l_0^2 p_0^2}{[l_0 - (h-l_1)]^4} (\\sigma_h^2 + \\sigma_{l_1}^2) } \\\\ &=\\frac{l_0 p_0}{[l_0 - (h-l_1)]^2} \\sqrt{\\sigma_h^2 + \\sigma_{l_1}^2 } \\end{align}$$\n",
    "</p>\n",
    "\n",
    "### Step 2: Measured distance h and l1 in cm"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "3ecaa7b7-be5a-4c0a-82fe-dddc1b8840e7",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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pwGAP6SlpXn2V61a5bPmmdtQFkAh+8Sg4OgTAxQtreHVWl+ds8kWFRUls2fPlv79+7uquCkLBLtT/ugTAwAlddEeMGCATwBj10ZoupuasCkL4P9QE+Mn1MQARUObjOrVqyeHDh3K87jOEaU1MjpysrimeigplAXc4hQ1MQCCwYYNG/INYJS2iKemppp8wY6yAHzRnAQgoHmvoFwU+ZyMsgCuIYh54YUXzJpCAFBcCrpujxvW96EsgGsIYvRXgK4hpP+RdD2hjz/+WM6fP1+YhwCAQunSpYvp86J9X/Ki6dHR0SZfsKMsgGsIYnThxWPHjsl//dd/yfXXX28WUtQVrHV4o64/9PPPPxfm4QDgirSzrg6jzosd2MyaNSvoO/UqygK4xj4x+qWhvwamT58u+/btM81LHTt2lLfeesusqXT77bfL66+/7jMREwBcC/2htGTJEqlevbpPutbQaLqb5omhLAA/DbHWORxWrFhhNg10xo8fL27FEGug6K1fv166du1q9ufMmWNWrHdDDUxeKAsEs4JeQ5knpoTfAAAF9/3338uNN95o9r/77jtXr51EWSCYMU8MgKATGRmZ574bURYA88QAAACHYrI7AADgSGWu9QHS09Pl008/NaORdOSSziHTu3dvqVKlStGcIQAAQFHXxLz99tvSvn172bRpk2RnZ5vFyXRfh1zrMQAAAH+5ptFJjRs3lm3btknFihV90k+fPi1t27aVb775RtyK0UkIFjpTd2HWJdLaWH8tAXDmzBnP901mZqZcd9114sZyKOmyAALlGnpNzUnafKT/eXIGMZqW3xThAJxlwYIFEh8fX+D8sbGxEhcXJ8GGcgACzzUFMTozr0481bx5czNbrzp06JDs2bNH/vM//7OozhFACRoxYoT069fPczsrK0tiYmLMflJSkoSFhbliIUbKAQg81zzZnfaD0aUHDh8+LPpQGsxoPxm3zqJpozkJwaokmzECqQmlpM+lpJ8fcHxzkr0+UqdOna7lYQAAAIpndNKXX34p9evXlxtuuMFsNWvWlIkTJ5rICQAAIGCDGG0bvvnmm2Xr1q3y9ddfy2uvvSaff/65GZH0888/F/1ZAgAAFEUQowuPzZw5U2655RYTzPzbv/2bCWhat24to0ePFn/R5qtHH31UqlWrJhUqVDDPp0O8bdonR0dF1K5d23Q27Natm+lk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AADAkaiJAQAAjkQQAwAAHIkgBgAAOBJBDAAAcCSCGAAA4EgEMQ7w5ptvSv369aV8+fLStm1b2bBhQ755k5KS5LbbbpNq1apJWFiYNGnSRGbOnCluKwdvX375pZQpU0Zat24tbiqDtWvXmiUvcm779u0Tt30Wzp8/Ly+++KLUrVvXDDFt2LCh/PWvfxU3lcNjjz2W5+fh5ptvFrd9HhYvXiytWrWSChUqSK1ateTxxx+XX375RdxUBm+88YY0bdrUXCcaN24s7733njiShYCWkJBghYaGWm+99ZaVkpJijRkzxrruuuusgwcP5pl/+/bt1ocffmjt3r3bOnDggPX+++9bFSpUsBYsWGC5qRxs6enpVoMGDaxevXpZrVq1stxUBl988YUu/2rt37/fOnLkiGf77bffLLd9Fvr162d16NDBWrNmjfl/sXnzZuvLL7+03FQO+n/B+3OQmppqVa1a1YqNjbXcVA4bNmywSpUqZc2ePdv64YcfzO2bb77Zuu+++yy3lMGbb75pVapUydzv+++/tz766COrYsWK1ooVKyynIYgJcO3bt7eefPJJn7QmTZpYzz//fIEf4/7777ceffRRy43l8OCDD1ovvfSS+aJ2ehBT2DKwg5iTJ09awaSw5fDJJ59Y4eHh1i+//GIFk2v9bli+fLkVEhJi/fjjj5abyuG1114zP2y8zZkzx4qKirLcUgadOnWyxo8f75Omgc9tt91mOQ3NSQHswoULsm3bNunVq5dPut7euHFjgR7jq6++Mnm7du0qbiuHd955R77//nszS6WbPwtt2rQxVebdu3eXL774QtxWDitWrJB27drJ9OnTpU6dOnLTTTfJ+PHjJSsrS9z83fD2229Ljx49TBObm8qhc+fOcujQIVm1apVZKfnYsWOyZMkSufvuu8UtZXD+/HnT7ORNm5W2bNkiFy9eFCchiAlgP//8s1y6dElq1qzpk663jx49etn76gra2vavX95PPfWUPPHEE+Kmcvj222/l+eefN23f2h/G6a6mDDRwWbhwoSxdulSWLVtm2r01kFm/fr24qRx++OEH01ds9+7dsnz5cpk1a5a5aOn/Czd+N6gjR47IJ5984ujvhastBw1i9HvhwQcflLJly0pkZKRcf/31MnfuXHFLGfTu3Vv+8pe/mOBHA7l//etfpo+YBjD6eE7i/G93F9DOd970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",
      "text/plain": [
       "<Figure size 600x400 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "\n",
    "# Open file data\n",
    "h, l1 = np.genfromtxt('h and L1.txt', unpack=True, skip_header=2)\n",
    "\n",
    "n = len(h)\n",
    "\n",
    "# convert from cm to m\n",
    "h = h /100\n",
    "l1 = l1 / 100\n",
    "\n",
    "# Parameters\n",
    "p0 = 1037 * 100 # mbar to pa\n",
    "rho = 1 * 1000 # g. cm-1 to kg. m-3\n",
    "l0 = 20 / 100 # length the test tube (cm to m)\n",
    "sig_h = sig_l1 = 1 /1000 # uncertainties (mm to m)\n",
    "\n",
    "# Calculate the uncertainties\n",
    "x = l1\n",
    "z = l0 -(h-l1)\n",
    "y = p1_minus_p0 = (l0 /z - 1) * p0\n",
    "sigma_y= l0 * p0 / (z)**2 * np.sqrt(sig_h**2 + sig_l1**2)\n",
    "\n",
    "#Plotting error bar\n",
    "def plot_data():\n",
    "    plt.figure(figsize=(6, 4))\n",
    "    plt.errorbar(l1, p1_minus_p0, yerr=sigma_y, xerr=sig_l1, marker='o', c='k', ls='', capsize=4)\n",
    "    plt.xlabel(r'$l_1 \\; /\\; \\mathrm{m}$')\n",
    "    plt.ylabel(r'$p_1 - p_0 \\; /\\;\\mathrm{Pa}$')\n",
    "    plt.savefig('Uncertainty in The gravitational acceleration.svg', bbox_inches='tight')\n",
    "plot_data()\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c6d317fa-7bd2-4acb-9c8c-1b879788dbef",
   "metadata": {},
   "source": [
    "### Step 3: Measure a straight line fit, $y = a \\pm bx$\n",
    "A straight line fit, $y = a \\pm bx$ through these data provides an estimated value for g:\n",
    "<p align='left'>\n",
    "    $$\\hat{\\beta}=\\begin{pmatrix} a\\\\b\\end{pmatrix}\\;where\\;a=\\frac{S_y S_{xx} - S_{xy} S_x}{nS_{xx} - S^2_x}\\;and\\;b=\\frac{nS_{xy} S_y S_x}{nS_{xx} - S^2_x},$$\n",
    "</p>\n",
    "where\n",
    "<p align='center'>\n",
    "    $$S_x=\\overset{n}{\\underset{i=1}{\\sum x_i}},\\;S_y=\\overset{n}{\\underset{i=1}{\\sum Y_i}},\\;S_{xx}=\\overset{n}{\\underset{i=1}{\\sum x_i^2}},\\;S_{xy}=\\overset{n}{\\underset{i=1}{\\sum x_iy_i}}.$$\n",
    "</p>\n",
    "\n",
    "The uncertainty in the fitted parameter b is\n",
    "<p align='center'>\n",
    "    $$\\sigma_b = \\sigma_y \\sqrt{\\frac{n}{nS_{xx} - S_x^2}}$$\n",
    "</p>\n",
    "and we can estimate the uncertainty in g:\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "48b7e7a3-1f42-4a16-9a94-c346decf32e1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "a, b = 113.64118138687233 9633.702167054678\n",
      "g-estimated = 9.633702167054679\n",
      "sigma-b= 1.1051296914381148\n"
     ]
    }
   ],
   "source": [
    "# Fit data\n",
    "Sx, Sy, Sxx, Sxy = np.sum(x), np.sum(y), np.sum(x*x), np.sum(x*y)\n",
    "Delta = n * Sxx - Sx**2\n",
    "a = (Sy*Sxx - Sxy * Sx) / Delta\n",
    "b = (n * Sxy - Sy * Sx) / Delta\n",
    "print('a, b =', a, b)\n",
    "g_est = b /rho\n",
    "print('g-estimated =', g_est)\n",
    "\n",
    "# Estimate uncertainty in the fitted parameter b\n",
    "sigma_b = np.mean(sigma_y) * np.sqrt(n / Delta) /rho\n",
    "print('sigma-b=',sigma_b)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "4c96ab1d-e53b-4b7d-b5dd-ea4d9d2a5d48",
   "metadata": {},
   "source": [
    "The result of this experiment is therefore $g = 9.6 \\pm 1.1 m.s^-2$."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c5f59668-7a30-4113-a3a1-a6218dc9f5dd",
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
   "version": "3.14.2"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
