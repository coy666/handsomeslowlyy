#include"sorting.h"
Sqlist* initsqlist(int contain)
{
	Sqlist* list = new Sqlist;
	list->r = new Element[contain+1];
	list->length = 0;
	list->contain = contain;
	return list;
}
void  printlist(Sqlist* list)
{
	if (list == NULL || list->length == 0)
	{
		cout << "print failly" << endl;
	}
	else
	{
		printf("Ë³Ðò±íÔªËØ£º\n");
		for (int i = 1; i <=list->length; i++)
		{
			cout << list->r[i].k << endl;
		}
	}
}
void input(Sqlist& l)
{
	if (!l.r || l.contain <= 0) return;
	for (int i = 1; i <=l.contain; i++)
	{
		cin >> l.r[i].k;
	}
	l.length = l.contain;
}
void insertsort(Sqlist& l)
{
	for (int i = 2; i <=l.length; ++i)
	{
		int j = 0;
		if (l.r[i].k < l.r[i - 1].k)
		{
			l.r[0] = l.r[i];
			l.r[i] = l.r[i - 1];
			for (j = i - 2; l.r[0].k < l.r[j].k; --j)
			{
				l.r[j + 1] = l.r[j];
			}
			l.r[j + 1] = l.r[0];
		}
			
	}
}
bool ifsorted(Sqlist& l)
{
	if (l.length <= 1)
	{
		return true;
	}
	else if (l.length < 0)
	{
		return false;
	}
	int i = 0;
	for (i = 1; i < l.length; ++i)
	{
		if (l.r[i].k > l.r[i + 1].k)
		{
			return false;
		}
	}
	return true;
}
int partition(Sqlist& l, int low, int high)
{
	l.r[0] = l.r[low];
	int pk = l.r[low].k;
	while (low < high)
	{
		while (low < high &&  l.r[high].k>=pk)
		{
			high--;
		}
		l.r[low] = l.r[high];
		while (low < high && l.r[low].k <= pk)
		{
			low++;
		}
		l.r[high] = l.r[low];
	}
	l.r[low] = l.r[0];
	return low;
}
void quicksort(Sqlist& l,int low,int high)
{
	if (low < high)
	{
		int pivotlocation = partition(l, low, high);
		quicksort(l, low, pivotlocation - 1);
		quicksort(l, pivotlocation +1,high );
	}
}
void heapajust(Sqlist& l, int s, int m)
{
	Element current = l.r[s];
	for (int j = 2 * s; j <= m; j *= 2)
	{
		if (j < m && l.r[j].k < l.r[j + 1].k)
		{
			j++;
		}
		if (current.k >= l.r[j].k)
		{
			break;
		}
		l.r[s] = l.r[j ];
		s = j;
	}
	l.r[s] = current;
}
void create(Sqlist& l)
{
	int n = l.length;
	for (int i = n / 2; i > 0; i--)
	{
		heapajust(l, i, n);
	}
}
void heapsort(Sqlist& l)
{
	create(l);
	for (int i = l.length; i > 1; i--)
	{
		Element temp = l.r[1];
		l.r[1] = l.r[i];
		l.r[i] = temp;
		heapajust(l, 1, i - 1);
	}
}
void top5(Sqlist& l)
{
	for (int i = 2; i <= l.length; ++i)
	{
		int j = 0;
		if (l.r[i].k > l.r[i - 1].k)
		{
			l.r[0] = l.r[i];
			 l.r[i-1] = l.r[i];
			for (j = i - 2; l.r[0].k > l.r[j].k; --j)
			{
				 l.r[j+1]=l.r[j ] ;
			}
			l.r[j + 1] = l.r[0];
		}

	}
	for (int i = 1; i <= 5; i++)
	{
		cout << l.r[i].k << endl;
	}
}