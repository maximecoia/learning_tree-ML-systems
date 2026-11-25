/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   disorder.c                                         :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/24 09:01:58 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * measure_disorder: how far from sorted.
 *
 * Receives values, size ints, the input before any operation. Returns
 * both counts, never their ratio: pairs, every pair of places i < j, and
 * mistakes, those pairs whose larger value comes first.
 * {4, 67, 3, 87, 23} gives 4 mistakes out of 10 pairs; {3, 1, 2}, 2 out of
 * 3; one value, or none, 0 out of 0.
 */
t_disorder	measure_disorder(const int *values, int size)
{
	t_disorder	disorder;
	int			i;
	int			j;

	disorder.mistakes = 0;
	disorder.pairs = (long)size * (size - 1) / 2;
	i = 0;
	while (i < size)
	{
		j = i + 1;
		while (j < size)
		{
			if (values[i] > values[j])
				disorder.mistakes++;
			j++;
		}
		i++;
	}
	return (disorder);
}

/*
 * disorder_regime: the regime of a disorder.
 *
 * Returns SIMPLE below 0.2, MEDIUM from 0.2 to below 0.5, COMPLEX from 0.5,
 * compared exactly, on integers: exactly 0.2 is MEDIUM, exactly 0.5
 * COMPLEX. A disorder with no pair is SIMPLE. 4 out of 10 gives MEDIUM.
 */
int	disorder_regime(t_disorder disorder)
{
	if (disorder.pairs == 0 || disorder.mistakes * 5 < disorder.pairs)
		return (SIMPLE);
	if (disorder.mistakes * 2 < disorder.pairs)
		return (MEDIUM);
	return (COMPLEX);
}

/*
 * strategy_name: the name of a selector.
 *
 * Returns the name the bench prints: "Simple" for SIMPLE, "Medium" for
 * MEDIUM, "Complex" for COMPLEX, "Adaptive" for ADAPTIVE.
 */
const char	*strategy_name(int strategy)
{
	if (strategy == SIMPLE)
		return ("Simple");
	if (strategy == MEDIUM)
		return ("Medium");
	if (strategy == COMPLEX)
		return ("Complex");
	return ("Adaptive");
}

/*
 * class_name: the name of a complexity class.
 *
 * Returns the class the bench prints for SIMPLE, MEDIUM or COMPLEX:
 * "O(n^2)", "O(n√n)" and "O(n log n)", the sign √ written as its three
 * UTF-8 bytes.
 */
const char	*class_name(int complexity_class)
{
	if (complexity_class == SIMPLE)
		return ("O(n^2)");
	if (complexity_class == MEDIUM)
		return ("O(n\342\210\232n)");
	return ("O(n log n)");
}
