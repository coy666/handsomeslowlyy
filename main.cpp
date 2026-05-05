#include"sorting.h"
int main()
{
	Sqlist* l = initsqlist(10);
	input(*l);
	cout << "未排序前长这样：" << endl;
	printlist(l);
	Sqlist insertList = *l;
	cout << "after insertsorting:" << endl;
	insertsort(insertList);
	printlist(&insertList);
	cout << '/0' << endl;
	Sqlist quicklist = *l;
	cout << "after quicksorting: " << endl;
	quicksort(quicklist, 1, quicklist.length);
	printlist(&quicklist);
	cout << '/0' << endl;
	Sqlist heaplist = *l;
	cout << "after heapsorting:" << endl;
	heapsort(heaplist);
	printlist(&heaplist);
	cout << '/0' << endl;
	insertsort(*l);
	printlist(l);
	cout << '/0' << endl;
	Sqlist top5list = *l;
	top5(top5list);
	cout << '/0' << endl;
	if (ifsorted(insertList) && ifsorted(quicklist) && ifsorted(heaplist))
	{
		cout << "YES...X3" << endl;
	}
}