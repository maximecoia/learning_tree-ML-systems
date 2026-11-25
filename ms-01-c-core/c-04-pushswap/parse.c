/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   parse.c                                            :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/23 13:56:29 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * str_equal: are two strings the same?
 *
 * Receives two strings. Returns 1 when they hold the same characters, one
 * for one, to their '\0', and 0 otherwise. "--bench" and "--bench" give 1;
 * "--benchx" and "--bench" give 0, and so do "--" and "--bench".
 */
static int	str_equal(const char *s1, const char *s2)
{
	int	i;

	i = 0;
	while (s1[i] != '\0' && s1[i] == s2[i])
		i++;
	return (s1[i] == s2[i]);
}

/*
 * read_option: one of the five options.
 *
 * Receives str, one word of the command line, and args. For "--bench",
 * sets args->bench to 1; for "--simple", "--medium", "--complex" and
 * "--adaptive", sets args->strategy to SIMPLE, MEDIUM, COMPLEX or ADAPTIVE.
 * Returns 1 then, and 0 for any other word, args untouched: "--fast",
 * "--", "-simple" and "--benchx" are no options.
 */
static int	read_option(const char *str, t_args *args)
{
	if (str_equal(str, "--bench"))
		args->bench = 1;
	else if (str_equal(str, "--simple"))
		args->strategy = SIMPLE;
	else if (str_equal(str, "--medium"))
		args->strategy = MEDIUM;
	else if (str_equal(str, "--complex"))
		args->strategy = COMPLEX;
	else if (str_equal(str, "--adaptive"))
		args->strategy = ADAPTIVE;
	else
		return (0);
	return (1);
}

/*
 * parse_int: one word read as an int.
 *
 * Receives str, a string, and value, where the int goes. When str is one
 * optional sign, '-' or '+', then at least one digit, then its end, and
 * its value fits in an int, writes that value in *value and returns 1.
 * Otherwise returns 0, *value untouched.
 * "42" gives 42, "+5" 5, "-0" 0, "007" 7, "-2147483648" the smallest int.
 * "", "-", "--3", "1.5", "1 2", "foo" and "2147483648" give 0; so does a
 * number of twenty digits.
 */
int	parse_int(const char *str, int *value)
{
	long	number;
	int		sign;
	int		i;

	number = 0;
	sign = 1;
	i = 0;
	if (str[i] == '-')
		sign = -1;
	if (str[i] == '-' || str[i] == '+')
		i++;
	if (str[i] == '\0')
		return (0);
	while (str[i] >= '0' && str[i] <= '9')
	{
		number = number * 10 + (str[i] - '0');
		if (number * sign > 2147483647 || number * sign < -2147483648L)
			return (0);
		i++;
	}
	if (str[i] != '\0')
		return (0);
	*value = number * sign;
	return (1);
}

/*
 * has_duplicate: two equal values?
 *
 * Receives values, size ints. Returns 1 when two of them are equal, where
 * ever they are, and 0 otherwise. {3, 5, 9, 5} and {1, 2, 2} give 1;
 * {1, 2, 3}, {7} and no value at all give 0.
 */
static int	has_duplicate(const int *values, int size)
{
	int	i;
	int	j;

	i = 0;
	while (i < size)
	{
		j = i + 1;
		while (j < size)
		{
			if (values[i] == values[j])
				return (1);
			j++;
		}
		i++;
	}
	return (0);
}

/*
 * parse_args: the whole command line.
 *
 * Receives argc and argv, as main does, and args to fill. The options come
 * first, any of the five, in any order; then the integers. The selector by
 * default is ADAPTIVE, and bench is 0.
 * Returns 1 when integers were read: args->values, a block from malloc,
 * holds them in their order, args->size counts them, and args->strategy
 * and args->bench say the options.
 * Returns -1 when there is nothing to sort: no argument, or options alone.
 * Returns 0 on a faulty input: a word that is no option and no int, an int
 * given twice, "1 +1" or "0 -0" say, or a malloc that fails. Nothing is
 * left allocated then.
 * ./push_swap --bench --simple 2 1 gives 1, {2, 1}, SIMPLE, bench 1.
 */
int	parse_args(int argc, char **argv, t_args *args)
{
	int	i;

	args->strategy = ADAPTIVE;
	args->bench = 0;
	args->size = 0;
	i = 1;
	while (i < argc && read_option(argv[i], args))
		i++;
	if (i == argc)
		return (-1);
	args->values = malloc(sizeof(int) * (argc - i));
	if (!args->values)
		return (0);
	while (i < argc && parse_int(argv[i], &args->values[args->size]))
	{
		args->size++;
		i++;
	}
	if (i == argc && !has_duplicate(args->values, args->size))
		return (1);
	free(args->values);
	return (0);
}
