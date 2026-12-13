using System.Collections.ObjectModel;
using System.ComponentModel;
using System.Runtime.CompilerServices;
using System.Text;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Documents;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Windows.Navigation;
using System.Windows.Shapes;

namespace WPF_Sec_A
{
    public class student : INotifyPropertyChanged
    {
        private string _name;
        private string _age;

        public string Name
        {
            get => _name;
            set
            {
                if (_name != value)
                {
                    _name = value;
                    OnPropertyChanged();
                }
            }
        }

        public string Age
        {
            get => _age;
            set
            {
                if (_age != value)
                {
                    _age = value;
                    OnPropertyChanged();
                }
            }
        }

        public event PropertyChangedEventHandler? PropertyChanged;

        protected void OnPropertyChanged([CallerMemberName] string propertyName = null)
        {
            PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(propertyName));
        }
    }

    public partial class MainWindow : Window
    {

        ObservableCollection<student> students = new ObservableCollection<student>();

       
        public MainWindow()
        {
            InitializeComponent();
            students.Add(new student { Name="faraz"});
            students.Add(new student { Name = "ali" });
            students.Add(new student { Name = "danish" });
            students.Add(new student { Name = "zayan" });
            my_gui_list.ItemsSource = students; 
        }
        private void click_add_student(object sender, RoutedEventArgs e)
        {
            student s = new student { Name=t1.Text, Age=t2.Text};
            students.Add(s);
        }
        private void click_delete_student(object sender, RoutedEventArgs e)
        {
            if (my_gui_list.SelectedItem != null)
            {
                students.Remove(my_gui_list.SelectedItem as student);
            }     
        }

        private void click_edit_student(object sender, RoutedEventArgs e)
        {
            if(my_gui_list.SelectedItem != null)
            {
                student temp = (my_gui_list.SelectedItem as student);

                temp.Name = t1.Text;
            }
        }
    }
}