import { Admin, ListGuesser, Resource, ShowGuesser } from "react-admin";
import { Layout } from "./Layout";
import { dataProvider } from "./dataProvider";
import { authProvider } from "./authprovider";
import { PrzedmiotyEdit, PrzedmiotyList, PrzedmiotyShow, SubjectCreate } from "./przedmioty";
import { CourseShow, CourseList } from "./courses";
import { KierunkiList, KierunkiShow } from "./kierunki";
import { PersonCreate, PersonEdit, PersonList } from "./users";

export const App = () => (
  <Admin layout={Layout} dataProvider={dataProvider} authProvider={authProvider}>
    <Resource
      name="wydziały"
      list={CourseList}
      show={CourseShow}
    />
    <Resource
      name="przedmioty"
      list={PrzedmiotyList}
      show={PrzedmiotyShow}
      edit={PrzedmiotyEdit}
      create={SubjectCreate}
    />
    <Resource
      name="kierunki"
      list={KierunkiList}
      show={KierunkiShow}
    />
    <Resource
      name="użytkownicy"
      list={PersonList}
      show={ShowGuesser}
      edit={PersonEdit}
      create={PersonCreate}
    />
  </Admin>
);
